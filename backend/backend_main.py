# backend_main.py
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json
from datetime import datetime, timedelta
from ingestion import fetch_feed
from anomaly import detect_ghost_bus

app = FastAPI(title="Ghost Bus Detector API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/buses")
async def get_buses():
    # Fetch live data from MTA API
    vehicle_feed = await fetch_feed("https://gtfsrt.prod.obanyc.com/vehiclePositions?key=cc885747-c842-4070-b101-5cff33e10b50")
    trip_feed = await fetch_feed("https://gtfsrt.prod.obanyc.com/tripUpdates?key=cc885747-c842-4070-b101-5cff33e10b50")

    valid_trips = {
        t.trip_update.trip.trip_id
        for t in trip_feed.entity
        if t.HasField("trip_update")
    }

    buses = []
    for ent in vehicle_feed.entity:
        if ent.HasField("vehicle"):
            v = ent.vehicle
            bus_id = v.vehicle.id
            trip_id = v.trip.trip_id
            lat, lon, ts = v.position.latitude, v.position.longitude, v.timestamp

            ghost = detect_ghost_bus(bus_id, trip_id, valid_trips)

            buses.append({
                "bus_id": bus_id,
                "trip_id": trip_id,
                "latitude": lat,
                "longitude": lon,
                "timestamp": ts,
                "is_ghost": ghost
            })
    return buses

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("✅ Client connected to WebSocket")
    try:
        while True:
            vehicle_feed = await fetch_feed("https://gtfsrt.prod.obanyc.com/vehiclePositions?key=cc885747-c842-4070-b101-5cff33e10b50")
            trip_feed = await fetch_feed("https://gtfsrt.prod.obanyc.com/tripUpdates?key=cc885747-c842-4070-b101-5cff33e10b50")

            valid_trips = {
                t.trip_update.trip.trip_id
                for t in trip_feed.entity
                if t.HasField("trip_update")
            }

            buses = []
            for ent in vehicle_feed.entity:
                if ent.HasField("vehicle"):
                    v = ent.vehicle
                    bus_id = v.vehicle.id
                    trip_id = v.trip.trip_id
                    lat, lon, ts = v.position.latitude, v.position.longitude, v.timestamp

                    ghost = detect_ghost_bus(bus_id, trip_id, valid_trips)

                    buses.append({
                        "bus_id": bus_id,
                        "trip_id": trip_id,
                        "latitude": lat,
                        "longitude": lon,
                        "timestamp": ts,
                        "is_ghost": ghost
                    })

            await websocket.send_json({"buses": buses})
            await asyncio.sleep(5)
    except Exception as e:
        print("WebSocket Error:", e)
        try:
            await websocket.close()
        except RuntimeError:
            # Ignore error if close message already sent
            pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
