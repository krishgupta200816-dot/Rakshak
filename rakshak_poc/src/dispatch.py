import math

def haversine_km(lat1, lon1, lat2, lon2):
    """Return great-circle distance between two latitude/longitude points."""
    radius_km = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return 2 * radius_km * math.asin(math.sqrt(a))

def nearest_available_ambulance(ambulances, incident_lat, incident_lon):
    available = ambulances[ambulances["status"].str.lower() == "available"].copy()
    if available.empty:
        return None
    available["distance_km"] = available.apply(
        lambda row: haversine_km(
            incident_lat, incident_lon, float(row["latitude"]), float(row["longitude"])
        ), axis=1
    )
    result = available.sort_values("distance_km").iloc[0].to_dict()
    result["distance_km"] = float(result["distance_km"])
    return result
