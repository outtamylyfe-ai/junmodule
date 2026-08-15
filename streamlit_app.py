from datetime import datetime
import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Semester Academic Tracker",
    page_icon="📚",
    layout="wide",
)

# 2. Custom CSS for Styling & Module Color Coding
st.markdown(
    """
<style>
    /* Global styles */
    .main { padding: 1rem 2rem; }
    
    /* Custom Card Styling */
    .module-card {
        border-radius: 12px;
        padding: 20px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
    }
    .module-title {
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 5px;
    }
    .module-subtitle {
        font-size: 1rem;
        opacity: 0.9;
        margin-bottom: 15px;
    }
    
    /* Theme Colors per Module */
    .card-fin322 { background: linear-gradient(135deg, #1E3A8A, #3B82F6); }
    .card-ict304 { background: linear-gradient(135deg, #065F46, #10B981); }
    .card-fin358 { background: linear-gradient(135deg, #991B1B, #EF4444); }
    .card-fin364 { background: linear-gradient(135deg, #5B21B6, #8B5CF6); }
    
    /* Event Item Styling */
    .event-box {
        background-color: rgba(255, 255, 255, 0.15);
        border-left: 4px solid #FFFFFF;
        padding: 10px 14px;
        border-radius: 6px;
        margin-top: 10px;
    }
    .days-badge {
        font-weight: bold;
        background-color: #FFFFFF;
        color: #1E293B;
        padding: 2px 8px;
        border-radius: 12px;
        font-size: 0.85rem;
    }
</style>
""",
    unsafe_allow_html=True,
)


# 3. Helper Functions
def get_days_left(target_date_str):
    if not target_date_str:
        return None, "Date TBD"
    target_date = datetime.strptime(target_date_str, "%Y-%m-%d").date()
    today = datetime.now().date()
    delta = (target_date - today).days

    if delta < 0:
        return delta, f"Passed ({abs(delta)} days ago)"
    elif delta == 0:
        return delta, "DUE TODAY!"
    else:
        return delta, f"{delta} days to event"


# 4. Data Structure for Modules & Assessment Events
modules = [
    {
        "code": "FIN322",
        "name": "Financial Data Science",
        "css_class": "card-fin322",
        "total_units": 6,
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
        "css_class": "card-ict304",
        "total_units": 6,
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
        "css_class": "card-fin358",
        "total_units": 6,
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
        "css_class": "card-fin364",
        "total_units": 6,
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

# 5. Header Section
st.title("📚 Academic Semester Dashboard")
st.caption(f"Today's Date: {datetime.now().strftime('%d %B %Y')}")
st.divider()

# 6. Sidebar: Study Unit Allocation Tool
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

if st.sidebar.button("Calculate Study Pace"):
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

# 7. Main Dashboard Grid Layout (2x2)
col1, col2 = st.columns(2)

for idx, mod in enumerate(modules):
    # Alternate columns for a clean grid layout
    target_col = col1 if idx % 2 == 0 else col2

    with target_col:
        # Build Event Cards HTML
        events_html = ""
        for ev in mod["events"]:
            days_num, countdown_text = get_days_left(ev["date"])
            formatted_date = (
                datetime.strptime(ev["date"], "%Y-%m-%d").strftime("%d %b %Y")
                if ev["date"]
                else "TBD"
            )

            events_html += f"""
            <div class="event-box">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <strong>📌 {ev['title']}</strong>
                    <span class="days-badge">{countdown_text}</span>
                </div>
                <div style="font-size: 0.88rem; opacity: 0.95; margin-top: 4px;">
                    📅 <b>Date:</b> {formatted_date} | 📖 <b>Scope:</b> {ev['scope']}
                </div>
            </div>
            """

        # Render Module Card
        st.markdown(
            f"""
        <div class="module-card {mod['css_class']}">
            <div class="module-title">{mod['code']}</div>
            <div class="module-subtitle">{mod['name']}</div>
            {events_html}
        </div>
        """,
            unsafe_allow_html=True,
        )

# 8. Interactive Unit Progress Tracker Section
st.divider()
st.subheader("📖 Study Unit Progress Tracker")
progress_cols = st.columns(4)

for idx, mod in enumerate(modules):
    with progress_cols[idx]:
        st.markdown(f"**{mod['code']}**")
        completed_units = st.multiselect(
            f"Completed Units",
            options=[f"Unit {i}" for i in range(1, 7)],
            key=f"progress_{mod['code']}",
        )
        progress_val = len(completed_units) / 6.0
        st.progress(progress_val)
        st.caption(f"{len(completed_units)} of 6 Units Completed")
