import asyncio
import websockets
import json
import random

async def send_fake_buses(websocket, path):
    while True:
        buses = []
        for i in range(5):  # generate 5 buses
            buses.append({
                "id": f"bus{i}",
                "lat": 40.73 + random.uniform(-0.01, 0.01),  # around NYC
                "lng": -73.99 + random.uniform(-0.01, 0.01),
                "is_ghost": random.choice([True, False])  # ghost or not
            })

        data = {"buses": buses}
        await websocket.send(json.dumps(data))
        print("📡 Sent buses:", data)
        await asyncio.sleep(5)

async def main():
    async with websockets.serve(send_fake_buses, "localhost", 8000):
        print("✅ Fake WebSocket server running on ws://localhost:8000")
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
