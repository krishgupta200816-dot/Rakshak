import json
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd

from src.dispatch import nearest_available_ambulance
from src.metrics import summarize_incidents
from src.simulator import create_demo_incident


# ==================================================
# 1. REVIEW LOG STORAGE
# ==================================================

REVIEW_LOG_PATH = Path("data/review_history.json")


def load_review_history():
    if REVIEW_LOG_PATH.exists():
        try:
            with open(REVIEW_LOG_PATH, "r", encoding="utf-8") as file:
                history = json.load(file)

                if isinstance(history, list):
                    return history

                return []

        except (json.JSONDecodeError, OSError):
            return []

    return []


def save_review_history(history):
    REVIEW_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(REVIEW_LOG_PATH, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


# ==================================================
# 2. STREAMLIT CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="RAKSHAK | Emergency Response",
    page_icon="🚑",
    layout="wide"
)

# ==================================================
# RAKSHAK PROFESSIONAL DASHBOARD STYLING
# ==================================================

st.markdown("""
<style>

    /* Main application background */
    .stApp {
        background-color: #0b1120;
        color: #f1f5f9;
    }

    /* Main title */
    h1 {
        color: #f8fafc !important;
        font-weight: 800 !important;
    }

    /* Section headings */
    h2, h3 {
        color: #38bdf8 !important;
        font-weight: 700 !important;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background-color: #172338;
        border: 1px solid #263750;
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #cbd5e1;
    }

    div[data-testid="stMetricValue"] {
        color: #38bdf8;
        font-weight: 800;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 42px;
        border: 1px solid #334155;
    }

    /* Data tables */
    div[data-testid="stDataFrame"] {
        border: 1px solid #263750;
        border-radius: 10px;
        overflow: hidden;
    }

    /* Captions */
    .stCaption {
        color: #94a3b8;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111c30;
    }

</style>
""", unsafe_allow_html=True)

# ==================== END DASHBOARD STYLING ====================


st.title("🚑 RAKSHAK — AI-Assisted Crash Response")

st.caption(
    "Hackathon proof of concept • Simulation mode • "
    "No real emergency services are contacted"
)


# ==================================================
# 3. INCIDENT INITIALIZATION
# ==================================================

if "incidents" not in st.session_state:
    st.session_state.incidents = pd.DataFrame(columns=[
        "incident_id",
        "location",
        "latitude",
        "longitude",
        "severity",
        "confidence",
        "status",
        "detection_source",
        "created_at"
    ])


ambulances = pd.read_csv("data/sample/ambulances.csv")


# ==================================================
# 4. DEMO INCIDENT GENERATION
# ==================================================

st.sidebar.header("Demo controls")

st.sidebar.info(
    "Generate a synthetic incident to demonstrate "
    "the end-to-end workflow."
)

if st.sidebar.button(
    "＋ Generate demo crash alert",
    use_container_width=True
):
    new_incident = create_demo_incident()

    st.session_state.incidents = pd.concat(
        [
            st.session_state.incidents,
            pd.DataFrame([new_incident])
        ],
        ignore_index=True
    )


# ==================================================
# 5. INCIDENT CONTROL ROOM
# ==================================================

incidents = st.session_state.incidents.copy()

total = len(incidents)

pending = (
    int((incidents["status"] == "Pending verification").sum())
    if total else 0
)

dispatched = (
    int((incidents["status"] == "Dispatch recommended").sum())
    if total else 0
)


c1, c2, c3 = st.columns(3)

c1.metric("Detected demo incidents", total)
c2.metric("Awaiting verification", pending)
c3.metric("Dispatch recommendations", dispatched)


st.subheader("Incident control room")

if incidents.empty:

    st.info(
        "No incidents yet. Use Generate demo crash alert "
        "in the sidebar to create a sample event."
    )

else:

    st.dataframe(
        incidents,
        use_container_width=True,
        hide_index=True
    )

    # Human verification of synthetic incidents

    pending_rows = incidents[
        incidents["status"] == "Pending verification"
    ]

    if not pending_rows.empty:

        st.subheader("Human verification")

        selected_id = st.selectbox(
            "Select an incident",
            pending_rows["incident_id"].tolist()
        )

        selected = pending_rows[
            pending_rows["incident_id"] == selected_id
        ].iloc[0]

        st.write(f"**Location:** {selected['location']}")

        st.write(
            f"**Model confidence (demo value):** "
            f"{selected['confidence']:.0%}"
        )

        st.write(f"**Severity estimate:** {selected['severity']}")

        st.warning(
            "This is a synthetic alert. "
            "Verification here is for demonstration only."
        )

        left, right = st.columns(2)

        with left:

            if st.button("Confirm incident", type="primary"):

                idx = st.session_state.incidents.index[
                    st.session_state.incidents["incident_id"]
                    == selected_id
                ][0]

                st.session_state.incidents.loc[
                    idx, "status"
                ] = "Dispatch recommended"

                st.rerun()

        with right:

            if st.button("Reject false alarm"):

                idx = st.session_state.incidents.index[
                    st.session_state.incidents["incident_id"]
                    == selected_id
                ][0]

                st.session_state.incidents.loc[
                    idx, "status"
                ] = "Rejected"

                st.rerun()


    # ==================================================
    # 6. AMBULANCE RECOMMENDATION
    # ==================================================

    confirmed = incidents[
        incidents["status"] == "Dispatch recommended"
    ]

    if not confirmed.empty:

        st.subheader("Nearest ambulance recommendation")

        selected_dispatch_id = st.selectbox(
            "Choose verified incident",
            confirmed["incident_id"].tolist(),
            key="dispatch_incident"
        )

        incident = confirmed[
            confirmed["incident_id"] == selected_dispatch_id
        ].iloc[0]

        ambulance = nearest_available_ambulance(
            ambulances,
            float(incident["latitude"]),
            float(incident["longitude"])
        )

        if ambulance is None:

            st.error("No available ambulance in the sample fleet.")

        else:

            a, b, d = st.columns(3)

            a.metric(
                "Recommended unit",
                ambulance["ambulance_id"]
            )

            b.metric(
                "Estimated straight-line distance",
                f"{ambulance['distance_km']:.2f} km"
            )

            d.metric(
                "Availability",
                ambulance["status"]
            )

            st.caption(
                "Distance is calculated from sample coordinates; "
                "this is not a road-route ETA."
            )

            st.dataframe(
                pd.DataFrame([ambulance]),
                use_container_width=True,
                hide_index=True
            )


# ==================================================
# 7. AMBULANCE FLEET AND PERFORMANCE
# ==================================================

st.subheader("Sample ambulance fleet")

st.dataframe(
    ambulances,
    use_container_width=True,
    hide_index=True
)

st.subheader("PoC performance summary")

st.json(
    summarize_incidents(st.session_state.incidents)
)


# ==================================================
# 8. YOLO VIDEO ANALYSIS REPORT
# ==================================================

st.divider()

st.header("🎥 AI Road-Scene Analysis")

st.caption(
    "YOLO object detection report generated in Google Colab. "
    "This is object detection evidence, not crash classification."
)

REPORT_PATH = Path("rakshak_report.json")

if REPORT_PATH.exists():

    try:

        with open(REPORT_PATH, "r", encoding="utf-8") as file:
            vision_report = json.load(file)

        st.success("YOLO analysis report loaded successfully!")

        st.subheader("Analysis Overview")

        detections = vision_report.get("detections", [])

        evidence = vision_report.get("evidence_frames", [])

        v1, v2, v3 = st.columns(3)

        v1.metric(
            "Frames Analysed",
            vision_report.get("frames_analyzed", 0)
        )

        v2.metric(
            "Total Object Detections",
            vision_report.get(
                "total_detections",
                len(detections)
            )
        )

        v3.metric(
            "Evidence Frames",
            len(evidence)
        )

        st.write(
            "**Incident Reference:**",
            vision_report.get("incident_id", "N/A")
        )

        st.write(
            "**Analysis Type:**",
            vision_report.get("analysis_type", "N/A")
        )

        st.write(
            "**Video File:**",
            vision_report.get("video_file", "N/A")
        )

        st.info(
            "AI crash confirmation: Not implemented. "
            "The model detects road users and objects only."
        )

        st.subheader("Detected Road Users")

        if detections:

            detection_df = pd.DataFrame(detections)

            st.dataframe(
                detection_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("No detection records found in the report.")

        st.subheader("Evidence Frame Details")

        if evidence:

            evidence_df = pd.DataFrame(evidence)

            st.dataframe(
                evidence_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("No evidence frame metadata found.")

    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:

        st.error(f"Could not load the YOLO report: {error}")

else:

    st.warning(
        "rakshak_report.json not found. "
        "Place the report in the project root folder."
    )


st.warning(
    "YOLO identifies road users in video frames. "
    "It does not determine whether a road accident occurred."
)

# ==================================================
# 8.1 VISUAL YOLO EVIDENCE GALLERY
# ==================================================

st.divider()

st.header("🖼️ Visual Evidence Gallery")

st.caption(
    "Annotated frames showing road-user detections "
    "produced by the YOLO object detection model."
)

EVIDENCE_DIR = Path("data/evidence")

if EVIDENCE_DIR.exists():

    evidence_images = sorted(
        EVIDENCE_DIR.glob("*.jpg")
    )

    if evidence_images:

        st.success(
            f"{len(evidence_images)} annotated evidence frames loaded."
        )

        columns = st.columns(3)

        for index, image_path in enumerate(evidence_images):

            with columns[index % 3]:

                st.image(
                    str(image_path),
                    caption=image_path.name,
                    use_container_width=True
                )

    else:

        st.warning(
            "No JPG evidence images found in data/evidence."
        )

else:

    st.warning(
        "Evidence folder not found. "
        "Create data/evidence and place the exported images inside it."
    )

st.info(
    "These frames demonstrate object detection only. "
    "They do not establish that a road accident occurred."
)

# ==================== END EVIDENCE GALLERY ====================


# ==================================================
# 9. HUMAN EVIDENCE REVIEW PANEL
# ==================================================

st.divider()

st.header("🧑‍💻 Human Evidence Review Panel")


# Load persistent history

if "review_history" not in st.session_state:

    st.session_state.review_history = load_review_history()


# Restore latest status from saved history

if "yolo_review_status" not in st.session_state:

    if st.session_state.review_history:

        st.session_state.yolo_review_status = (
            st.session_state.review_history[-1]["Status"]
        )

    else:

        st.session_state.yolo_review_status = "Awaiting review"


st.write(
    "The control-room operator reviews the available "
    "video-analysis evidence and records the review outcome."
)

st.info(
    "This process records an operator's review. "
    "It does not confirm that an actual road accident occurred."
)


st.subheader("Current review status")

st.metric(
    "Evidence review",
    st.session_state.yolo_review_status
)


left, right = st.columns(2)


# Mark evidence as reviewed

with left:

    if st.button(
        "✓ Mark evidence as reviewed",
        type="primary"
    ):

        st.session_state.yolo_review_status = "Reviewed"

        new_record = {
            "Action": "Evidence reviewed",
            "Status": "Reviewed",
            "Timestamp": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )
        }

        st.session_state.review_history.append(new_record)

        save_review_history(
            st.session_state.review_history
        )

        st.rerun()


# Flag evidence for investigation

with right:

    if st.button("⚠ Flag for further investigation"):

        st.session_state.yolo_review_status = (
            "Further investigation required"
        )

        new_record = {
            "Action": "Flagged for investigation",
            "Status": "Further investigation required",
            "Timestamp": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )
        }

        st.session_state.review_history.append(new_record)

        save_review_history(
            st.session_state.review_history
        )

        st.rerun()


# Display current result

if st.session_state.yolo_review_status == "Reviewed":

    st.success("Evidence review recorded successfully.")

elif (
    st.session_state.yolo_review_status
    == "Further investigation required"
):

    st.warning("Evidence flagged for further investigation.")


# ==================================================
# 10. REVIEW ACTIVITY HISTORY
# ==================================================

st.subheader("Review activity history")

if st.session_state.review_history:

    history_df = pd.DataFrame(
        st.session_state.review_history
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.caption("No review actions have been recorded yet.")


st.caption(
    "Review history is stored locally in "
    "data/review_history.json."
)

# ==================== END OF RAKSHAK APP ====================

# ==================================================
# 11. RAKSHAK SYSTEM HEALTH CHECK
# ==================================================

st.divider()

st.header("🛠️ RAKSHAK System Health")

health_checks = {
    "YOLO Analysis Report": Path("rakshak_report.json").exists(),
    "Evidence Images": (
        Path("data/evidence").exists()
        and any(Path("data/evidence").glob("*.jpg"))
    ),
    "Ambulance Dataset": Path("data/sample/ambulances.csv").exists(),
    "Review History": Path("data/review_history.json").exists(),
    "Dispatch Module": Path("src/dispatch.py").exists(),
    "Incident Simulator": Path("src/simulator.py").exists(),
    "Metrics Module": Path("src/metrics.py").exists()
}

healthy_count = sum(health_checks.values())
total_checks = len(health_checks)

col1, col2 = st.columns(2)

col1.metric("Components available", f"{healthy_count}/{total_checks}")
col2.metric(
    "Readiness",
    f"{healthy_count / total_checks * 100:.0f}%"
)

st.subheader("Component status")

for component, is_available in health_checks.items():

    if is_available:
        st.success(f"✓ {component} — Available")

    else:
        st.error(f"✗ {component} — Missing")

st.caption(
    "This panel checks file availability only. "
    "It does not prove that every component is functioning correctly."
)

# ==================== END SYSTEM HEALTH ====================
