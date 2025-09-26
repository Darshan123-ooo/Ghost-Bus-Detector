# anomaly.py

def detect_ghost_bus(bus_id, trip_id, valid_trips):
    """
    Detect ghost buses:
    - If trip_id is missing OR
    - If trip_id not in the current TripUpdates feed
    """
    if not trip_id:
        return True
    if trip_id not in valid_trips:
        return True
    return False
