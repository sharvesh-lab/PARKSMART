HARDWARE_MODE = "simulation"


def get_hardware_status():
    return {
        "mode": HARDWARE_MODE,
        "connected": False,
        "message": "Running in software simulation mode"
    }


def process_sensor_reading(distance_cm):
    if distance_cm is None:
        return "unknown"

    if distance_cm < 10:
        return "occupied"

    return "available"