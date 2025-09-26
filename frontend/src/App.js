import React, { useEffect, useState, useRef } from "react";
import MapComponent from "./components/MapComponent";
import { subscribeBuses, unsubscribeBuses } from "./services/ws";
import "./App.css";

function App() {
  const [buses, setBuses] = useState({});
  const [connected, setConnected] = useState(false);
  const [lastUpdate, setLastUpdate] = useState(null);
  const [theme, setTheme] = useState("light");
  const timerRef = useRef(null);
  const [secondsToUpdate, setSecondsToUpdate] = useState(5);

  useEffect(() => {
    subscribeBuses((data) => {
      setBuses((prev) => {
        const updated = { ...prev };
        data.forEach((bus) => {
          updated[bus.bus_id] = { ...updated[bus.bus_id], ...bus };
        });
        return updated;
      });
      setConnected(true);
      setLastUpdate(new Date());
      setSecondsToUpdate(5);
    });

    return () => unsubscribeBuses();
  }, []);

  useEffect(() => {
    if (secondsToUpdate === 0) {
      setSecondsToUpdate(5);
    }
    timerRef.current = setInterval(() => {
      setSecondsToUpdate((prev) => (prev > 0 ? prev - 1 : 5));
    }, 1000);
    return () => clearInterval(timerRef.current);
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  const busList = Object.values(buses);
  const totalBuses = busList.length;
  const healthyBuses = busList.filter((bus) => !bus.is_ghost).length;
  const ghostBuses = busList.filter((bus) => bus.is_ghost).length;

  const toggleTheme = () => {
    setTheme(theme === "light" ? "dark" : "light");
  };

  return (
    <div className={`App ${theme}`}>
      <header className="app-header">
        <h1>GHOST BUS DETECTOR</h1>
        <button onClick={toggleTheme} className="theme-toggle">
          Switch to {theme === "light" ? "Dark" : "Light"} Theme
        </button>
      </header>
      <div className="app-container">
        <div className="dashboard">
          <div className="status">
            <div className={`connection ${connected ? "connected" : "disconnected"}`}>
              <span className="status-dot"></span>
              {connected ? "Connected" : "Disconnected"}
            </div>
          </div>
          <div className="counts">
            <div className="count-item">
              <h3>Total Buses</h3>
              <p>{totalBuses}</p>
            </div>
            <div className="count-item healthy">
              <h3>Healthy Buses</h3>
              <p>{healthyBuses}</p>
            </div>
            <div className="count-item ghost">
              <h3>Ghost Buses</h3>
              <p>{ghostBuses}</p>
            </div>
          </div>
          <div className="update-info">
            <h3>Last Update:</h3>
            <p>{lastUpdate ? lastUpdate.toLocaleTimeString() : "-"}</p>
            <h3>Next Update In:</h3>
            <p>{secondsToUpdate} seconds</p>
          </div>
        </div>
        <div className="map-container">
          <MapComponent buses={buses} />
        </div>
      </div>
    </div>
  );
}

export default App;
