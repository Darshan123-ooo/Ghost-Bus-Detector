import aiohttp
import asyncio
import datetime
from google.transit import gtfs_realtime_pb2
from anomaly import detect_ghost_bus

# 🔑 Your MTA API Key
MTA_KEY = "cc885747-c842-4070-b101-5cff33e10b50"

# GTFS-Realtime Feeds
VEHICLE_FEED_URL = f"https://gtfsrt.prod.obanyc.com/vehiclePositions?key={MTA_KEY}"
TRIP_FEED_URL = f"https://gtfsrt.prod.obanyc.com/tripUpdates?key={MTA_KEY}"

# ---------- Helpers ----------
async def fetch_feed(url):
    """Fetch GTFS-RT feed and return parsed FeedMessage"""
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            raw = await resp.read()
            if resp.status != 200:
                raise Exception(f"Failed to fetch feed: HTTP {resp.status}")
            feed = gtfs_realtime_pb2.FeedMessage()
            feed.ParseFromString(raw)
            return feed

# ---------- Main Loop ----------
async def main_loop():
    while True:
        try:
            # Fetch both feeds
            vehicle_feed = await fetch_feed(VEHICLE_FEED_URL)
            trip_feed = await fetch_feed(TRIP_FEED_URL)

            # Collect all valid trip_ids from trip updates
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

                    # Ghost detection = trip_id not in trip updates
                    ghost = detect_ghost_bus(bus_id, trip_id, valid_trips)

                    if ghost:
                        print(f"🚨 Ghost Bus Detected: {bus_id} trip={trip_id} at ({lat}, {lon})")

                    buses.append({
                        "bus_id": bus_id,
                        "trip_id": trip_id,
                        "latitude": lat,
                        "longitude": lon,
                        "timestamp": ts,
                        "is_ghost": ghost
                    })

            # For testing, print number of buses fetched
            print(f"Fetched {len(buses)} buses from live feed")

            # TODO: Send buses data to backend WebSocket server for frontend consumption

            await asyncio.sleep(5)

        except Exception as e:
            print(f"Error in ingestion loop: {e}")
            await asyncio.sleep(10)


if __name__ == "__main__":
    asyncio.run(main_loop())
