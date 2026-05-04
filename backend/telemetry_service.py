import os
import fastf1
import pandas as pd

# Create cache folder relative to this file
CACHE_DIR = os.path.join(os.path.dirname(__file__), "cache")
os.makedirs(CACHE_DIR, exist_ok=True)

fastf1.Cache.enable_cache(CACHE_DIR)

# Load session once (good for performance)
session = fastf1.get_session(2024, "Bahrain", "R")
session.load()


def get_driver_telemetry(driver_code: str):
    laps = session.laps.pick_driver(driver_code.upper())
    fastest_lap = laps.pick_fastest()
    tel = fastest_lap.get_car_data().add_distance()

    return {
        "driver": driver_code.upper(),
        "distance": tel["Distance"].tolist(),
        "speed": tel["Speed"].tolist(),
        "throttle": tel["Throttle"].tolist(),
        "brake": tel["Brake"].tolist(),
        "gear": tel["nGear"].tolist(),
    }


def get_driver_laps(driver_code: str):
    laps = session.laps.pick_driver(driver_code.upper())
    result = []

    for _, lap in laps.iterlaps():
        result.append({
            "lap_number": int(lap["LapNumber"]),
            "lap_time": float(lap["LapTime"].total_seconds()) if not pd.isna(lap["LapTime"]) else None,
            "sector1": float(lap["Sector1Time"].total_seconds()) if not pd.isna(lap["Sector1Time"]) else None,
            "sector2": float(lap["Sector2Time"].total_seconds()) if not pd.isna(lap["Sector2Time"]) else None,
            "sector3": float(lap["Sector3Time"].total_seconds()) if not pd.isna(lap["Sector3Time"]) else None,
        })

    return result
