import React, { useEffect, useState } from "react";
import { subscribeBuses, unsubscribeBuses, isConnected } from "../services/ws";

const WsTest = () => {
  const [messages, setMessages] = useState([]);
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    // Check connection status on mount
    setConnected(isConnected());

    // Subscribe to bus updates
    subscribeBuses((data) => {
      console.log("🚍 Bus update received:", data);
      setMessages((prev) => [data, ...prev].slice(0, 10)); // keep only last 10
    });

    // Cleanup when component unmounts
    return () => {
      unsubscribeBuses();
    };
  }, []);

  return (
    <div style={{ padding: "1rem", background: "#111", color: "#0f0" }}>
      <h2>🔌 WebSocket Test</h2>
      <p>Status: {connected ? "🟢 Connected" : "🔴 Not Connected"}</p>

      <h3>Last Bus Updates:</h3>
      <pre style={{ maxHeight: "300px", overflowY: "auto", background: "#222", padding: "10px" }}>
        {messages.length > 0
          ? JSON.stringify(messages, null, 2)
          : "Waiting for bus updates..."}
      </pre>
    </div>
  );
};

export default WsTest;
