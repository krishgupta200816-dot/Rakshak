from datetime import datetime
from uuid import uuid4
import random

# Synthetic demo locations and scores. Replace with validated model outputs later.
DEMO_LOCATIONS = [
    ("NH-48 Demo Blackspot A", 26.9124, 75.7873),
    ("Jaipur Ring Road Demo Junction", 26.8467, 75.8050),
    ("Ajmer Road Demo Corridor", 26.8850, 75.6500),
]

def create_demo_incident():
    location, lat, lon = random.choice(DEMO_LOCATIONS)
    return {
        "incident_id": f"RK-{uuid4().hex[:6].upper()}",
        "location": location,
        "latitude": lat,
        "longitude": lon,
        "severity": random.choice(["Medium", "High"]),
        "confidence": round(random.uniform(0.72, 0.97), 2),
        "status": "Pending verification",
        "detection_source": "Synthetic demo event (not AI inference)",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
