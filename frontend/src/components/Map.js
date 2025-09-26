// ws.js
const socket = new WebSocket("ws://localhost:8000/ws");

socket.onopen = () => console.log("✅ Connected to backend WebSocket");
socket.onclose = () => console.log("❌ Disconnected from backend WebSocket");
socket.onerror = (err) => console.error("WebSocket error:", err);

export const subscribeBuses = (callback) => {
  socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    callback(data.buses);
  };
};

export const unsubscribeBuses = () => {
  socket.onmessage = null;
};
