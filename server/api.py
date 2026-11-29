from datetime import date as Date

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from database import (
    init_db,
    check_doctor_availability,
    get_all_doctors,
    get_all_appointments,
)

app = FastAPI(title="CareDesk API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite default
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/api/doctors")
def list_doctors():
    return get_all_doctors()


@app.get("/api/doctors/{name}/slots")
def doctor_slots(name: str, date: str | None = Query(default=None)):
    if date is None:
        date = Date.today().isoformat()
    # Reuse the same function the voice agent calls, so both show identical data
    return check_doctor_availability(doctor_name=name, date=date)


@app.get("/api/appointments")
def list_appointments():
    # Returns every column, including department and coverage_status
    return get_all_appointments()