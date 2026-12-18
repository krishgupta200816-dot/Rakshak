# 🚑 RAKSHAK — AI-Assisted Rapid Ambulance Dispatch

**Team Quantum Coders | IIT Madras Road Safety Hackathon**

RAKSHAK is an AI-assisted emergency response proof of concept designed to demonstrate how road-scene monitoring, human verification and ambulance recommendations could help improve emergency response workflows following road accidents.

## 🎯 Problem Statement

Delayed accident reporting and manual verification can slow down emergency response. RAKSHAK explores a technology-assisted approach to reduce delays through video-based road-user detection, operator review and ambulance recommendation.

## 💡 Proposed Solution

RAKSHAK demonstrates a control-room workflow combining:

1. YOLO-based road-user detection from video.
2. Visual evidence presentation for human operators.
3. Human review and activity logging.
4. Synthetic incident generation and verification.
5. Nearest available ambulance recommendation using geographic distance.

## ✨ Implemented Features

- **Control Room Dashboard:** Streamlit-based incident monitoring.
- **YOLO Object Detection:** Identifies road users such as people and vehicles.
- **Video Evidence Gallery:** Displays annotated detection frames.
- **Human Evidence Review:** Allows operators to record review decisions.
- **Persistent Review History:** Saves review actions in JSON.
- **Incident Simulation:** Generates synthetic demo alerts.
- **Ambulance Recommendation:** Recommends the nearest available sample ambulance.
- **System Health Panel:** Checks the availability of important project files.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | Control-room dashboard |
| YOLOv8 | Object detection |
| OpenCV | Video processing |
| PyTorch | Model execution in Google Colab |
| Pandas | Data handling |
| NumPy | Numerical operations |
| JSON | Report and review-history storage |

## 🏗️ System Workflow

```text
Road Video
    |
    v
YOLO Object Detection
    |
    v
Annotated Evidence Frames
    |
    v
Human Evidence Review
    |
    v
Synthetic Incident Simulation
    |
    v
Human Incident Verification
    |
    v
Nearest Ambulance Recommendation
    |
    v
Control Room Dashboard
```

## 📂 Project Structure

```text
rakshak_poc/
│
├── app.py
├── requirements.txt
├── rakshak_report.json
│
├── src/
│   ├── __init__.py
│   ├── simulator.py
│   ├── dispatch.py
│   └── metrics.py
│
├── data/
│   ├── sample/
│   │   └── ambulances.csv
│   ├── evidence/
│   └── review_history.json
│
└── models/
    └── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/krishgupta200816-dot/Rakshak.git
```

### 2. Enter the project directory

```bash
cd Rakshak/rakshak_poc
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the dashboard

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## ⚠️ Current Limitations

RAKSHAK is a hackathon proof of concept, not a production emergency dispatch system.

- YOLO currently performs general object detection, not accident classification.
- Demo incidents and ambulance coordinates are synthetic.
- Ambulance selection uses straight-line geographic distance, not road routing or real ETA.
- Human review records operator actions but does not independently establish that an accident occurred.
- No real ambulance or emergency service is contacted.
- The current system has not been validated for real-world emergency deployment.

## 🚀 Future Scope

- Train and validate an accident classification model using labelled road accident videos.
- Integrate existing roadside CCTV infrastructure.
- Add GPS-based ambulance tracking.
- Integrate road-network routing and real-time traffic information.
- Develop secure integration with authorised emergency response systems.
- Conduct field testing and false-alarm analysis.

## 👨‍💻 Team

**Team Quantum Coders**

Developed for the IIT Madras Road Safety Hackathon.

## System Architecture
<img width="1604" height="2938" alt="mermaid-diagram" src="https://github.com/user-attachments/assets/68815046-79e8-4f17-bff5-dff9e399d424" />

Current prototype limitation: YOLOv8 performs road-user object detection, not crash classification. Incident generation and ambulance recommendations are simulated. No real emergency dispatch is performed.
---

*RAKSHAK explores how AI-assisted monitoring and human decision-making could contribute to faster emergency response.*
