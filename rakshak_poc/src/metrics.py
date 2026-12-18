def summarize_incidents(incidents):
    total = len(incidents)
    if total == 0:
        return {
            "total_incidents": 0,
            "confirmed": 0,
            "rejected": 0,
            "pending_verification": 0,
            "note": "No events generated yet. Metrics will populate during the demo."
        }
    statuses = incidents["status"].value_counts().to_dict()
    return {
        "total_incidents": total,
        "confirmed": int(statuses.get("Dispatch recommended", 0)),
        "rejected": int(statuses.get("Rejected", 0)),
        "pending_verification": int(statuses.get("Pending verification", 0)),
        "note": "Counts are from synthetic PoC events, not real-world performance."
    }
