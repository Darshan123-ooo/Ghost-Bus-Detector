import React, { useRef } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  Popup,
  Tooltip,
} from "react-leaflet";
import L from "leaflet";

// ✅ Correct Bus Icons
const blueBusIcon = new L.Icon({
  iconUrl: "/blue-bus.png",
  iconSize: [35, 35],
  iconAnchor: [17, 34],
  popupAnchor: [0, -30],
});

const redBusIcon = new L.Icon({
  iconUrl: "/red-bus.png",
  iconSize: [35, 35],
  iconAnchor: [17, 34],
  popupAnchor: [0, -30],
});

function MapComponent({ buses }) {
  const markersRef = useRef({});

  const formatTimestamp = (ts) => {
    if (!ts) return "-";
    const date = new Date(ts * 1000);
    return date.toLocaleTimeString();
  };

  const busList = Object.values(buses);

  const center =
    busList.length > 0
      ? [busList[0].latitude, busList[0].longitude]
      : [40.7128, -74.006];

  return (
    <div>
      <MapContainer center={center} zoom={14} style={{ height: "80vh" }}>
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution="&copy; OpenStreetMap contributors"
        />

        {/* Bus markers */}
        {busList.map((bus) => (
          <Marker
            key={bus.bus_id}
            position={[bus.latitude, bus.longitude]}
            icon={bus.is_ghost ? redBusIcon : blueBusIcon}
            ref={(el) => {
              if (el) markersRef.current[bus.bus_id] = el;
            }}
          >
            <Popup>
              <strong>Bus ID:</strong> {bus.bus_id} <br />
              <strong>Status:</strong>{" "}
              {bus.is_ghost ? "Ghost 👻" : "Active ✅"} <br />
              <strong>Latitude:</strong> {bus.latitude.toFixed(5)} <br />
              <strong>Longitude:</strong> {bus.longitude.toFixed(5)} <br />
              <strong>Last Update:</strong> {formatTimestamp(bus.timestamp)}{" "}
              <br />
              {bus.speed !== undefined && (
                <>
              <strong>Speed:</strong> {bus.speed} km/h
              <br />
            </>
          )}
          <strong>Trip ID:</strong> {bus.trip_id || "-"}
        </Popup>
        <Tooltip direction="top" offset={[0, -20]} opacity={1}>
          {bus.bus_id} - {bus.is_ghost ? "Ghost 👻" : "Active ✅"}
        </Tooltip>
      </Marker>
    ))}

        {/* Trails */}
        {/* Removed all blue and red lines (trails) */}
        {/* {Object.keys(trails).map((busId) => (
          <Polyline
            key={busId}
            positions={trails[busId]}
            color={buses[busId]?.is_ghost ? "red" : "blue"}
          />
        ))} */}
      </MapContainer>
    </div>
  );
}

export default MapComponent;
