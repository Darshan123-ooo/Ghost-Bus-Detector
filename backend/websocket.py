from fastapi import APIRouter, WebSocket
import asyncio
import json

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("✅ Client connected to WebSocket")

    while True:
        # Example: dummy bus data
        buses = [
            {"id": "Bus101", "lat": 12.9716, "lng": 77.5946},
            {"id": "Bus102", "lat": 12.2958, "lng": 76.6394},
        ]
        await websocket.send_text(json.dumps({"buses": buses}))
        await asyncio.sleep(5)  # send every 5 seconds
