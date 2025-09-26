# app.py
from flask import Flask, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO
import asyncio
import asyncpg

DB_CONFIG = {
    "user": "postgres",
    "password": "9108434707",
    "database": "ghostbus",
    "host": "127.0.0.1",
    "port": 5432
}

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="eventlet")

# ---------- Helpers ----------
async def fetch_latest_buses():
    conn = await asyncpg.connect(**DB_CONFIG)
    try:
        rows = await conn.fetch("""
            SELECT bus_id, trip_id, latitude, longitude,
                   to_timestamp(timestamp) as ts, is_ghost
            FROM vehicle_positions
            WHERE timestamp > extract(epoch from now() - interval '2 minutes')
        """)
        return [dict(r) for r in rows]
    finally:
        await conn.close()

# HTTP route (optional, frontend can also fetch via REST)
@app.route("/api/vehicles")
def get_vehicles():
    buses = asyncio.run(fetch_latest_buses())
    return jsonify(buses)

# ---------- WebSocket Updates ----------
def start_bus_updates():
    async def update_loop():
        while True:
            buses = await fetch_latest_buses()
            socketio.emit("bus_update", buses)
            await asyncio.sleep(5)  # push every 5 seconds
    asyncio.run(update_loop())

# Run WebSocket updates in background
import threading
threading.Thread(target=start_bus_updates, daemon=True).start()

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
