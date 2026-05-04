📘 F1 Live Telemetry Dashboard (Progress README)
A lightweight F1 telemetry dashboard built using FastAPI, Next.js (App Router), and Recharts.
This project currently supports:

Fetching real F1 telemetry data from a FastAPI backend

Displaying a Speed vs Distance chart in the frontend

Live driver selection (e.g., VER, HAM, LEC, NOR)

Automatic data merging for chart‑friendly formatting

____________________________________________________________________________

🚀 Project Structure

f1-telemetry-dashboard/
│
├── backend/          # FastAPI backend
│   ├── main.py
│   ├── .venv/
│   └── requirements.txt
│
└── frontend/         # Next.js frontend (App Router)
    ├── app/
    │   └── page.tsx
    ├── package.json
    └── node_modules/

____________________________________________________________________________

🏎️ Backend (FastAPI)
✔ Features implemented
Endpoint to fetch telemetry for a given driver
GET /telemetry/{driver}

Returns arrays for:

distance

speed

throttle

brake

gear

CORS enabled for frontend access

Backend runs on: http://127.0.0.1:8000 (127.0.0.1 in Bing)

____________________________________________________________________________

💻 Frontend (Next.js + Recharts)
✔ Features implemented
Client‑side React component ("use client")

Fetches telemetry from backend

Merges arrays into chart‑friendly objects

Displays Speed vs Distance using Recharts

Driver input box updates the chart live

Frontend runs on: http://localhost:3000

____________________________________________________________________________

📊 Current UI (Speed vs Distance)
The dashboard currently displays:

A title: F1 Telemetry Dashboard

A driver input field (default: VER)

A Recharts line graph showing:

X‑axis: Distance (meters)

Y‑axis: Speed (km/h)

Smooth red speed curve

Tooltip + grid + legend

This graph allows you to visually inspect:

Braking zones

Acceleration zones

Corner speeds

Straight‑line top speed