# RAKSHAK — AI-Assisted Rapid Ambulance Dispatch

## 1. Theme and problem
Emergency care that saves crash victims. Road crashes at high-risk locations may be detected late, delaying emergency response.

## 2. Solution overview
Rakshak is a proof-of-concept control-room dashboard for reviewing potential crash alerts and recommending a nearby available ambulance.

## 3. How it works
Day 1 uses synthetic incident events to demonstrate the workflow. An operator confirms or rejects an alert. Confirmed events are matched to the nearest available ambulance using straight-line geographic distance.

## 4. Setup and run
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Run `pip install -r requirements.txt`.
4. Run `streamlit run app.py`.

## 5. Data or components
The included ambulance coordinates are synthetic demo data. No CCTV, audio sensor, live GPS, hospital, or emergency-service connection is included in this initial build.

## 6. Results
The initial build supports synthetic alert generation, human review, nearest-available-ambulance recommendation, and basic event counts. No real-world accuracy, response-time, or survival-impact results have been measured. Distance is straight-line distance, not road distance.

## 7. Demo and pitch links
Add the final demo video and pitch deck links here before submission.

## 8. Team
Team - Quantum Coder
Krish Gupta — Solo Developer: End-to-end prototype development, including the Streamlit dashboard, YOLO workflow integration, evidence gallery, review history, and system UI.

## Safety and scope
This is a hackathon demonstration only. It does not contact 108/112, dispatch real vehicles, or provide emergency response instructions. In a real emergency, contact the appropriate local emergency service.
