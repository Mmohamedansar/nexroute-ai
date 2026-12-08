
import { useEffect, useState } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  Popup,
  Polyline,
  useMap,
} from "react-leaflet";
import L from "leaflet";
import "./index.css";


const API =
  import.meta.env.VITE_API_BASE_URL ||
  "http://127.0.0.1:8000";


const vehicleIcon = new L.DivIcon({
  className: "",
  html: '<div style="background:#16a34a;border:3px solid white;border-radius:50%;width:20px;height:20px;box-shadow:0 2px 10px #0008"></div>',
  iconSize: [20, 20],
  iconAnchor: [10, 10],
});

function FitMap({ locations }) {
  const map = useMap();

  useEffect(() => {
    if (locations.length === 1) {
      map.setView(
        [Number(locations[0].latitude), Number(locations[0].longitude)],
        14,
      );
    } else if (locations.length > 1) {
      map.fitBounds(
        locations.map((item) => [
          Number(item.latitude),
          Number(item.longitude),
        ]),
        { padding: [35, 35] },
      );
    }
  }, [locations, map]);

  return null;
}

export default function App() {
  const [token, setToken] = useState("");
  const [locations, setLocations] = useState([]);
  const [connected, setConnected] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [lastUpdate, setLastUpdate] = useState("");

  async function loadLocations() {
    if (!token.trim()) {
      setError("Enter your API token to load vehicle locations.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API}/api/tracking/gps/?vehicle=1`, {
        headers: { Authorization: `Token ${token.trim()}` },
      });

      if (!response.ok) {
        throw new Error(
          response.status === 401 || response.status === 403
            ? "Authentication failed. Check your API token."
            : `GPS API returned HTTP ${response.status}.`,
        );
      }

      const data = await response.json();
      const records = Array.isArray(data) ? data : data.results || [];

      setLocations(records);
      setLastUpdate(new Date().toLocaleTimeString());
    } catch (err) {
      setError(
        err.message ||
          "Cannot connect to the backend. Check that Django and Daphne are running.",
      );
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    if (!token.trim()) return undefined;

    loadLocations();

    const timer = window.setInterval(loadLocations, 15000);
    return () => window.clearInterval(timer);
  }, [token]);

  useEffect(() => {
    if (!token.trim()) {
      setConnected(false);
      return undefined;
    }

    
const WS_BASE_URL = API.replace(/^http/, "ws");

const socket = new WebSocket(
  `${WS_BASE_URL}/ws/tracking/vehicles/`,
);

    socket.onopen = () => setConnected(true);
    socket.onclose = () => setConnected(false);
    socket.onerror = () => setConnected(false);

    socket.onmessage = (event) => {
      try {
        const message = JSON.parse(event.data);

        if (message.type === "vehicle_location_update") {
          setLocations((previous) => {
            const existing = previous.find(
              (item) => item.vehicle === message.vehicle_id,
            );

            const newRecord = {
              id: `live-${message.vehicle_id}`,
              vehicle: message.vehicle_id,
              vehicle_registration: message.registration_number,
              latitude: message.latitude,
              longitude: message.longitude,
              speed_kmh: message.speed_kmh,
              recorded_at: message.recorded_at || new Date().toISOString(),
            };

            if (!existing) return [newRecord, ...previous];

            return [
              newRecord,
              ...previous.filter(
                (item) => item.vehicle !== message.vehicle_id,
              ),
            ];
          });

          setLastUpdate(new Date().toLocaleTimeString());
        }
      } catch {
        setError("Received an unreadable WebSocket message.");
      }
    };

    return () => socket.close();
  }, [token]);

  const latest = locations[0];
  const vehicleCount = new Set(locations.map((item) => item.vehicle)).size;

  const path = [...locations]
    .reverse()
    .map((item) => [
      Number(item.latitude),
      Number(item.longitude),
    ]);

  return (
    <div className="app">
      <header className="topbar">
        <div>
          <div className="brand">
            NexRoute <span>AI</span>
          </div>
          <div className="subtitle">
            Real-Time Logistics &amp; Supply Chain Control Tower
          </div>
        </div>
        <div className="connection">
          {connected ? "● Live connected" : "○ Disconnected"}
        </div>
      </header>

      <main className="container">
        <h1 className="page-title">Fleet Overview</h1>
        <p className="muted">
          Monitor vehicle locations and GPS history from your operations
          dashboard.
        </p>

        <section className="panel" style={{ padding: 18, marginTop: 22 }}>
          <label htmlFor="token">API authentication token</label>
          <div
            style={{
              display: "flex",
              gap: 10,
              marginTop: 10,
              flexWrap: "wrap",
            }}
          >
            <input
              id="token"
              type="password"
              autoComplete="off"
              placeholder="Paste your admin token"
              value={token}
              onChange={(event) => setToken(event.target.value)}
              style={{
                flex: "1 1 260px",
                minWidth: 0,
                padding: 11,
                borderRadius: 8,
                border: "1px solid #40516b",
                background: "#0b1120",
                color: "#e8edf5",
              }}
            />
            <button
              className="refresh-button"
              onClick={loadLocations}
              disabled={loading}
            >
              {loading ? "Loading..." : "Load GPS data"}
            </button>
          </div>
          {error && <div className="error">{error}</div>}
          <div className="subtitle" style={{ marginTop: 10 }}>
            Refreshes GPS history every 15 seconds while a token is entered.
            Token is not saved to local storage.
          </div>
        </section>

        <section className="stats">
          <div className="stat-card">
            <div className="stat-label">Vehicles in GPS history</div>
            <div className="stat-value">{vehicleCount}</div>
          </div>
          <div className="stat-card">
            <div className="stat-label">Latest recorded speed</div>
            <div className="stat-value">
              {latest?.speed_kmh ?? "—"}
              {latest?.speed_kmh != null ? " km/h" : ""}
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-label">Last data update</div>
            <div className="stat-value" style={{ fontSize: 20 }}>
              {lastUpdate || "Waiting"}
            </div>
          </div>
        </section>

        <section className="content-grid">
          <div className="panel">
            <div className="panel-header">Live Vehicle Map</div>
            <MapContainer
              center={[13.0827, 80.2707]}
              zoom={12}
              scrollWheelZoom
              className="map"
            >
              <TileLayer
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              />

              <FitMap locations={locations} />

              {locations.map((item) => (
                <Marker
                  key={item.id}
                  position={[
                    Number(item.latitude),
                    Number(item.longitude),
                  ]}
                  icon={vehicleIcon}
                >
                  <Popup>
                    <strong>{item.vehicle_registration}</strong>
                    <br />
                    Speed: {item.speed_kmh ?? "—"} km/h
                    <br />
                    Coordinates: {item.latitude}, {item.longitude}
                  </Popup>
                </Marker>
              ))}

              {path.length > 1 && (
                <Polyline positions={path} color="#16a34a" weight={4} />
              )}
            </MapContainer>
          </div>

          <div className="panel">
            <div className="panel-header">Tracked Vehicles</div>
            <div className="vehicle-list">
              {locations.length === 0 ? (
                <p className="muted">
                  Enter your API token and load GPS data to view vehicles.
                </p>
              ) : (
                [...new Map(
                  locations.map((item) => [item.vehicle, item]),
                ).values()].map((item) => (
                  <div className="vehicle-item" key={item.vehicle}>
                    <div className="vehicle-name">
                      {item.vehicle_registration}
                    </div>
                    <div style={{ marginTop: 9 }}>
                      <span className="status">GPS available</span>
                    </div>
                    <div className="vehicle-detail">
                      Speed: {item.speed_kmh ?? "—"} km/h
                      <br />
                      Latitude: {item.latitude}
                      <br />
                      Longitude: {item.longitude}
                      <br />
                      Recorded: {item.recorded_at
                        ? new Date(item.recorded_at).toLocaleString()
                        : "—"}
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>
        </section>
      </main>
    </div>
  );
}
