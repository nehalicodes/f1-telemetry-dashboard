from fastapi import FastAPI
from telemetry_service import get_driver_telemetry, get_driver_laps
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all origins (frontend)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/telemetry/{driver_code}")
def telemetry(driver_code: str):
    return get_driver_telemetry(driver_code)


@app.get("/laps/{driver_code}")
def laps(driver_code: str):
    return get_driver_laps(driver_code)
