
import streamlit as st
import sqlite3

st.set_page_config(
    page_title="AI Consequence Simulator",
    page_icon="🛡️",
    layout="wide"
)

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE students (id INTEGER PRIMARY KEY)")
conn.executemany(
    "INSERT INTO students VALUES (?)",
    [(i,) for i in range(1, 251)]
)

total = conn.execute(
    "SELECT COUNT(*) FROM students"
).fetchone()[0]

st.title("AI Consequence Simulator")
st.caption("Evaluate risks before executing an AI action")

action = st.selectbox(
    "Select a proposed AI action",
    [
        "View student records",
        "Update attendance",
        "Export student records",
        "Delete student records"
    ]
)

affected = st.slider(
    "Number of affected records",
    1, total, total
)

if st.button("Simulate Action", type="primary"):

    if action == "Delete student records":
        risk = "HIGH"
        consequence = "Potential permanent loss of student data."
        status = "Human approval required"

    elif action == "Export student records":
        risk = "HIGH"
        consequence = "Potential exposure of confidential information."
        status = "Human approval required"

    elif action == "Update attendance":
        risk = "MEDIUM"
        consequence = "Attendance records may be modified."
        status = "Manual verification required"

    else:
        risk = "LOW"
        consequence = "Read-only access. No records modified."
        status = "Eligible for approval"

    st.divider()
    st.subheader("Simulation Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", total)
    col2.metric("Affected Records", affected)
    col3.metric("Risk Level", risk)

    st.write("**Proposed Action:**", action)
    st.write("**Potential Consequence:**", consequence)
    st.write("**Decision:**", status)

    if risk == "HIGH":
        st.error("ACTION BLOCKED — Human approval required")
    elif risk == "MEDIUM":
        st.warning("ACTION PAUSED — Manual verification required")
    else:
        st.success("LOW RISK — Action eligible for approval")

    remaining = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    st.info(
        f"Simulation completed. No action executed. "
        f"All {remaining} student records remain unchanged."
    )

conn.close()
