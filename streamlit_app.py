from datetime import datetime
import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Semester Academic Tracker",
    page_icon="📚",
    layout="wide",
)

# 2. Helper Function for Countdown Calculation
def get_days_left(target_date_str):
    if not target_date_str:
        return "Date TBD", "off"
    target_date = datetime.strptime(target_date_str, "%Y-%m-%d").date()
    today = datetime.now().date()
    delta = (target_date - today).days

    if delta < 0:
        return f"Passed ({abs(delta)} days ago)", "off"
    elif delta == 0:
        return "DUE TODAY!", "inverse"
    else:
        return f"{delta} days left", "normal"


# 3. Data Structure for Modules & Assessment Events
modules = [
    {
        "code": "FIN322",
        "name": "Financial Data Science",
        "theme": "blue",
        "events": [
            {
                "title": "Class Test",
                "date": "2026-10-10",
                "scope": "Study Units 1–4",
            },
            {
                "title": "Final Exam",
                "date": "2026-11-10",
                "scope": "Study Units 1–6",
            },
        ],
    },
    {
        "code": "ICT304",
        "name": "NLP for Generative AI",
        "theme": "green",
        "events": [
            {
                "title": "TMA Due",
                "date": "2026-09-13",
                "scope": "TMA Submission",
            },
            {
                "title": "ECA Due",
                "date": "2026-11-01",
                "scope": "ECA Submission",
            },
        ],
    },
    {
        "code": "FIN358",
        "name": "Financial Markets & Management",
        "theme": "red",
        "events": [
            {
                "title": "Class Test",
                "date": "",
                "scope": "Study Units 1–2 (Date TBD)",
            },
            {"title": "GBA", "date": "", "scope": "Due date TBD"},
            {"title": "ECA", "date": "", "scope": "Due date TBD"},
        ],
    },
    {
        "code": "FIN364",
        "name": "Fintech Innovation & Transformation",
        "theme": "violet",
        "events": [
            {
                "title": "Class Test",
                "date": "2026-10-12",
                "scope": "Study Units TBD",
            },
            {
                "title": "Final Exam",
                "date": "2026-10-16",
                "scope": "Study Units 1–6",
            },
        ],
    },
]

# 4. Header Section
st.title("📚 Academic Semester Dashboard")
st.caption(f"Today's Date: {datetime.now().strftime('%d %B %Y')}")
st.divider()

# 5. Sidebar: Study Unit Allocation Planner
st.sidebar.header("🎯 Study Unit Planner")
st.sidebar.write("Allocate study units across your available preparation days.")

selected_module = st.sidebar.selectbox(
    "Select Module", [m["code"] for m in modules]
)
start_unit = st.sidebar.number_input(
    "Start Unit", min_value=1, max_value=6, value=1
)
end_unit = st.sidebar.number_input(
    "End Unit", min_value=start_unit, max_value=6, value=4
)
target_exam_date = st.sidebar.date_input(
    "Target Completion Date", value=datetime(2026, 10, 10)
)

if st.sidebar.button("Calculate Study Pace", type="primary"):
    today_date = datetime.now().date()
    days_available = (target_exam_date - today_date).days
    units_to_study = (end_unit - start_unit) + 1

    if days_available > 0:
        days_per_unit = round(days_available / units_to_study, 1)
        st.sidebar.success(
            f"**Plan for {selected_module}:**\n\n"
            f"- **Units:** {units_to_study} (Unit {start_unit} to {end_unit})\n"
            f"- **Time Remaining:** {days_available} days\n"
            f"- **Pace:** ~**{days_per_unit} days** per Study Unit"
        )
    else:
        st.sidebar.error("Target date must be in the future!")

# 6. Main Dashboard Layout (Native Streamlit Containers)
col1, col2 = st.columns(2)

for idx, mod in enumerate(modules):
    target_col = col1 if idx % 2 == 0 else col2

    with target_col:
        # Uses native Streamlit bordered container
        with st.container(border=True):
            # Header color accent using native markdown badges
            st.subheader(f":{mod['theme']}[{mod['code']}] — {mod['name']}")

            for ev in mod["events"]:
                countdown_text, delta_color = get_days_left(ev["date"])
                formatted_date = (
                    datetime.strptime(ev["date"], "%Y-%m-%d").strftime(
                        "%d %b %Y"
                    )
                    if ev["date"]
                    else "TBD"
                )

                # Inner card box for each event
                with st.container(border=True):
                    m_col1, m_col2 = st.columns([2, 1])
                    with m_col1:
                        st.markdown(f"**📌 {ev['title']}**")
                        st.caption(
                            f"📅 **Date:** {formatted_date} | 📖 **Scope:** {ev['scope']}"
                        )
                    with m_col2:
                        st.metric(
                            label="Countdown",
                            value=countdown_text,
                            delta_color=delta_color,
                        )

# 7. Interactive Unit Progress Tracker Section
st.divider()
st.subheader("📖 Study Unit Progress Tracker")
progress_cols = st.columns(4)

for idx, mod in enumerate(modules):
    with progress_cols[idx]:
        with st.container(border=True):
            st.markdown(f":{mod['theme']}[**{mod['code']}**]")
            completed_units = st.multiselect(
                "Completed Units",
                options=[f"Unit {i}" for i in range(1, 7)],
                key=f"progress_{mod['code']}",
            )
            progress_val = len(completed_units) / 6.0
            st.progress(progress_val)
            st.caption(f"{len(completed_units)} of 6 Units Completed")
