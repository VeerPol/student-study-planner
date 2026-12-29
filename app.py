import sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path
import pandas as pd
import streamlit as st

DB = Path(__file__).with_name("study_planner.db")
SUBJECTS = ["Mathematics", "Computer Science", "Cybersecurity", "Finance", "Other"]
PRIORITIES = ["High", "Medium", "Low"]
st.set_page_config(page_title="Student Study Planner", page_icon="📚", layout="wide")

def db():
    return sqlite3.connect(DB, check_same_thread=False)

def init():
    with db() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, title TEXT NOT NULL, subject TEXT NOT NULL, due TEXT NOT NULL, priority TEXT NOT NULL, minutes INTEGER NOT NULL, done INTEGER DEFAULT 0, notes TEXT DEFAULT '', created TEXT NOT NULL)""")
        c.execute("""CREATE TABLE IF NOT EXISTS sessions(id INTEGER PRIMARY KEY, subject TEXT NOT NULL, day TEXT NOT NULL, minutes INTEGER NOT NULL, notes TEXT DEFAULT '')""")

def tasks():
    with db() as c:
        return pd.read_sql_query("SELECT * FROM tasks ORDER BY done, due", c)

def sessions():
    with db() as c:
        return pd.read_sql_query("SELECT * FROM sessions ORDER BY day DESC", c)

init()
today = date.today()
st.title("📚 Student Study Planner")
st.caption("Organise assignments, stay ahead of deadlines, and track your study time.")
with st.sidebar:
    st.title("Workspace")
    page = st.radio("Navigate", ["Dashboard", "My Tasks", "Study Sessions", "Weekly Plan", "About"])
    st.divider()
    st.caption("Local-first app • Your data stays on this device")

if page == "Dashboard":
    t, s = tasks(), sessions()
    total = len(t)
    completed = int(t.done.sum()) if total else 0
    overdue = int(((t.done == 0) & (pd.to_datetime(t.due).dt.date < today)).sum()) if total else 0
    week_start = today - timedelta(days=today.weekday())
    minutes = int(s[pd.to_datetime(s.day).dt.date >= week_start].minutes.sum()) if not s.empty else 0
    a,b,c,d = st.columns(4)
    a.metric("Total tasks", total)
    b.metric("Completed", completed, f"{completed/total:.0%}" if total else "—")
    c.metric("Pending", total-completed)
    d.metric("Overdue", overdue)
    st.divider()
    left,right = st.columns([1.2,1])
    with left:
        st.subheader("Your progress")
        if total: st.progress(completed/total, text=f"{completed} of {total} tasks completed")
        else: st.info("Add your first task in My Tasks.")
        st.subheader("Upcoming deadlines")
        if total:
            upcoming=t[(t.done==0)].copy()
            upcoming["due"]=pd.to_datetime(upcoming.due).dt.date
            upcoming=upcoming[upcoming.due>=today].head(6)
            if upcoming.empty: st.success("No upcoming deadlines.")
            for _,r in upcoming.iterrows():
                st.write(f"**{r.title}** · {r.subject} · {r.due.strftime('%d %b')}")
                st.caption(f"{r.priority} priority · {r.minutes} min")
    with right:
        st.subheader("Study time this week")
        st.metric("Hours logged", f"{minutes/60:.1f} h", f"{minutes} minutes")
        if not s.empty:
            chart=s.groupby("subject",as_index=False).minutes.sum().sort_values("minutes",ascending=False)
            st.bar_chart(chart.set_index("subject"))
        else: st.info("Log a study session to see your subject breakdown.")

elif page == "My Tasks":
    st.subheader("Add a task")
    with st.form("add_task",clear_on_submit=True):
        title=st.text_input("Task or assignment",placeholder="e.g. Complete database assignment")
        a,b,c=st.columns(3)
        subject=a.selectbox("Subject",SUBJECTS)
        due=b.date_input("Due date",value=today,min_value=today)
        priority=c.selectbox("Priority",PRIORITIES,index=1)
        d,e=st.columns(2)
        minutes=d.number_input("Estimated time (minutes)",5,1440,60,5)
        notes=e.text_input("Notes (optional)")
        submit=st.form_submit_button("＋ Add task",type="primary",use_container_width=True)
        if submit:
            if not title.strip(): st.error("Enter a task title.")
            else:
                with db() as con:
                    con.execute("INSERT INTO tasks(title,subject,due,priority,minutes,notes,created) VALUES(?,?,?,?,?,?,?)",(title.strip(),subject,due.isoformat(),priority,int(minutes),notes.strip(),datetime.now().isoformat()))
                st.success("Task added.")
                st.rerun()
    st.divider()
    st.subheader("Your tasks")
    t=tasks()
    if t.empty: st.info("No tasks yet. Add your first task above.")
    else:
        a,b=st.columns(2)
        status=a.selectbox("Status",["All","Pending","Completed"])
        subject_filter=b.selectbox("Subject",["All"]+SUBJECTS)
        if status=="Pending": t=t[t.done==0]
        if status=="Completed": t=t[t.done==1]
        if subject_filter!="All": t=t[t.subject==subject_filter]
        for _,r in t.iterrows():
            with st.container(border=True):
                x,y,z=st.columns([.08,.72,.2])
                checked=x.checkbox("Done",value=bool(r.done),key=f"done_{r.id}",label_visibility="collapsed")
                if checked!=bool(r.done):
                    with db() as con: con.execute("UPDATE tasks SET done=? WHERE id=?",(int(checked),int(r.id)))
                    st.rerun()
                y.markdown(f"**{r.title}**")
                y.caption(f"{r.subject} · Due {date.fromisoformat(r.due).strftime('%d %b %Y')} · {r.priority} · {r.minutes} min")
                if not r.done and date.fromisoformat(r.due)<today: z.error("Overdue")
                elif r.done: z.success("Completed")
                else: z.info("Pending")
                if r.notes: st.caption(r.notes)
                if z.button("Delete",key=f"del_{r.id}"):
                    with db() as con: con.execute("DELETE FROM tasks WHERE id=?",(int(r.id),))
                    st.rerun()

elif page == "Study Sessions":
    st.subheader("Log a study session")
    with st.form("add_session",clear_on_submit=True):
        a,b=st.columns(2)
        subject=a.selectbox("Subject studied",SUBJECTS)
        day=b.date_input("Date",value=today,max_value=today)
        minutes=st.number_input("Duration (minutes)",5,1440,45,5)
        notes=st.text_input("What did you study? (optional)")
        if st.form_submit_button("Save session",type="primary"):
            with db() as con: con.execute("INSERT INTO sessions(subject,day,minutes,notes) VALUES(?,?,?,?)",(subject,day.isoformat(),int(minutes),notes.strip()))
            st.success("Session saved.")
            st.rerun()
    st.divider()
    s=sessions()
    if s.empty: st.info("No study sessions logged yet.")
    else:
        st.dataframe(s.rename(columns={"day":"Date","subject":"Subject","minutes":"Minutes","notes":"Notes"})[["Date","Subject","Minutes","Notes"]],use_container_width=True,hide_index=True)
        st.download_button("Download session history (CSV)",s.to_csv(index=False).encode("utf-8"),"study-sessions.csv","text/csv")

elif page == "Weekly Plan":
    st.subheader("Weekly plan")
    start=today-timedelta(days=today.weekday())
    st.caption(f"{start.strftime('%d %b')} – {(start+timedelta(days=6)).strftime('%d %b %Y')}")
    t=tasks()
    if t.empty: st.info("Add tasks to build your weekly plan.")
    else:
        t["due_day"]=pd.to_datetime(t.due).dt.date
        week=t[(t.due_day>=start)&(t.due_day<=start+timedelta(days=6))]
        if week.empty: st.success("No deadlines this week. Use the time to revise.")
        for i in range(7):
            day=start+timedelta(days=i)
            rows=week[week.due_day==day]
            with st.expander(f"{day.strftime('%A, %d %b')} · {len(rows)} task(s)",expanded=day==today):
                if rows.empty: st.caption("Nothing due.")
                for _,r in rows.iterrows(): st.write(f"{'✅' if r.done else '⬜'} **{r.title}** — {r.subject} ({r.priority})")

else:
    st.subheader("About Student Study Planner")
    st.markdown("""
    A simple academic productivity app built with **Python, Streamlit, SQLite and Pandas**.

    **Features**
    - Organise assignments and study goals with due dates and priorities.
    - Mark tasks complete and filter by subject or status.
    - Record study sessions and review your history.
    - View weekly deadlines and study progress.
    - Export study-session history as CSV.

    **Privacy:** Tasks and study sessions are saved in a local SQLite database on the device running the app. No account or external API is required.

    **Run locally:** Install dependencies with pip install -r requirements.txt, then launch with streamlit run app.py.
    """)
    st.info("Back up the local database file if you want to preserve your planner data.")
