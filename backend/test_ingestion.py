# backend/test_ingestion.py
import asyncio
from ingestion import fetch_data

async def main():
    feed = await fetch_data()
    print(f"Number of vehicles fetched: {len(feed.entity)}\n")

    for ent in feed.entity[:5]:  # print only first 5 vehicles
        if ent.HasField("vehicle"):
            v = ent.vehicle
            print(
                f"Bus ID: {v.vehicle.id}, "
                f"Lat: {v.position.latitude}, "
                f"Lon: {v.position.longitude}, "
                f"Timestamp: {v.timestamp}"
            )

if __name__ == "__main__":
    asyncio.run(main())
