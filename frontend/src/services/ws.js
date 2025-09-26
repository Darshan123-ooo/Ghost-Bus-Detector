let socket = null;

export const subscribeBuses = (callback) => {
  if (!socket) {
    console.log("Attempting to connect WebSocket to ws://localhost:8000/ws");
    socket = new WebSocket("ws://localhost:8000/ws");
  }

  socket.onopen = () => {
    console.log("✅ WebSocket connected");
  };

  socket.onmessage = (event) => {
    console.log("Received WebSocket message:", event.data);
    try {
      const data = JSON.parse(event.data);
      if (data.buses) {
        // Map to expected keys for frontend
        const mappedBuses = data.buses.map((bus) => ({
          bus_id: bus.bus_id,
          latitude: bus.latitude,
          longitude: bus.longitude,
          timestamp: bus.timestamp,
          is_ghost: bus.is_ghost,
        }));
        callback(mappedBuses);
      }
    } catch (err) {
      console.error("❌ Error parsing WebSocket data:", err);
    }
  };

  socket.onclose = () => {
    console.log("🔌 WebSocket closed");
  };

  socket.onerror = (err) => {
    console.error("⚠️ WebSocket error:", err);
  };
};

export const unsubscribeBuses = () => {
  if (socket) {
    socket.close();
    socket = null;
    console.log("🛑 WebSocket unsubscribed");
  }
};
