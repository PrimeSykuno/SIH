import { useEffect, useState } from "react";
import {
  MapContainer,
  TileLayer,
  CircleMarker,
  Popup,
  useMap,
} from "react-leaflet";
import "leaflet/dist/leaflet.css";
import "./App.css";

const API_URL = "https://sih-9292.onrender.com/docs";

const locations = [
  "Shillong, Meghalaya",
  "Aizawl, Mizoram",
  "Gangtok, Sikkim",
  "Itanagar, Arunachal Pradesh",
  "Kohima, Nagaland",
  "Imphal, Manipur",
  "Agartala, Tripura",
  "Guwahati, Assam",
];

const locationData = {
  "Shillong, Meghalaya": {
    latitude: 25.5788,
    longitude: 91.8933,
    elevation: 1496,
    risk: "HIGH",
  },
  "Aizawl, Mizoram": {
    latitude: 23.7271,
    longitude: 92.7176,
    elevation: 1132,
    risk: "MODERATE",
  },
  "Gangtok, Sikkim": {
    latitude: 27.3389,
    longitude: 88.6065,
    elevation: 1650,
    risk: "LOW",
  },
  "Itanagar, Arunachal Pradesh": {
    latitude: 27.0844,
    longitude: 93.6053,
    elevation: 350,
    risk: "HIGH",
  },
  "Kohima, Nagaland": {
    latitude: 25.6751,
    longitude: 94.1086,
    elevation: 1444,
    risk: "MODERATE",
  },
  "Imphal, Manipur": {
    latitude: 24.817,
    longitude: 93.9368,
    elevation: 786,
    risk: "LOW",
  },
  "Agartala, Tripura": {
    latitude: 23.8315,
    longitude: 91.2868,
    elevation: 12,
    risk: "LOW",
  },
  "Guwahati, Assam": {
    latitude: 26.1445,
    longitude: 91.7362,
    elevation: 55,
    risk: "MODERATE",
  },
};

function MapController({ location }) {
  const map = useMap();

  useEffect(() => {
    const data = locationData[location];

    if (!data) return;

    map.flyTo([data.latitude, data.longitude], 8, {
      duration: 1.2,
    });

    setTimeout(() => {
      map.invalidateSize();
    }, 300);
  }, [location, map]);

  return null;
}

function App() {
  const [location, setLocation] = useState(locations[0]);

  const [form, setForm] = useState({
    rainfall_1h: 25,
    rainfall_24h: 85,
    rainfall_7d: 180,
    soil_moisture: 0.65,
    slope: 35,
    elevation: 1496,
    historical_events: 1,
    ndvi_change: -0.1,
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const selectedLocation = locationData[location];

  const updateField = (field, value) => {
    setForm((prev) => ({
      ...prev,
      [field]: Number(value),
    }));
  };

  const handleLocationChange = (newLocation) => {
    setLocation(newLocation);
    setResult(null);
    setError("");

    const data = locationData[newLocation];

    setForm((prev) => ({
      ...prev,
      elevation: data.elevation,
    }));
  };

  const predictRisk = async () => {
    setLoading(true);
    setError("");

    try {
      const coordinates = locationData[location];

      const requestBody = {
        latitude: coordinates.latitude,
        longitude: coordinates.longitude,
        ...form,
      };

      console.log("Sending prediction request:", requestBody);

      const response = await fetch(`${API_URL}/api/v1/risk/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(requestBody),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => null);

        throw new Error(
          errorData?.detail
            ? JSON.stringify(errorData.detail)
            : `Server returned ${response.status}`
        );
      }

      const data = await response.json();

      console.log("Prediction response:", data);

      setResult(data);
    } catch (err) {
      console.error("Prediction error:", err);

      setError(
        err.message ||
          "Unable to connect to the AI server. Make sure the FastAPI backend is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const riskClass = result?.risk_level?.toLowerCase() || "unknown";

  const getRiskColor = (risk) => {
    switch (risk) {
      case "CRITICAL":
        return "#7f1d1d";
      case "HIGH":
        return "#dc2626";
      case "MODERATE":
        return "#f59e0b";
      case "LOW":
        return "#16a34a";
      default:
        return "#64748b";
    }
  };

  const getCurrentRisk = (city) => {
    if (city === location && result?.risk_level) {
      return result.risk_level.toUpperCase();
    }

    return locationData[city].risk;
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">🏔️</div>

          <div>
            <h1>LandslideGuard</h1>
            <span>AI EARLY WARNING SYSTEM</span>
          </div>
        </div>

        <nav>
          <button className="nav-item active">◉ Dashboard</button>
          <button className="nav-item">◈ Risk Monitoring</button>
          <button className="nav-item">⚠ Alerts</button>
          <button className="nav-item">▣ Reports</button>
        </nav>

        <div className="sidebar-bottom">
          <div className="system-status">
            <span className="status-dot"></span>

            <div>
              <strong>System Online</strong>
              <small>AI Engine Connected</small>
            </div>
          </div>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <p className="eyebrow">SMART INDIA HACKATHON 2026</p>

            <h2>Early Warning & Risk Monitoring</h2>

            <p className="subtitle">
              AI-powered landslide risk assessment for Northeast India
            </p>
          </div>

          <div className="header-status">
            <span className="status-dot"></span>
            LIVE MONITORING
          </div>
        </header>

        <section className="location-bar">
          <div>
            <span className="label">MONITORING LOCATION</span>

            <select
              value={location}
              onChange={(e) => handleLocationChange(e.target.value)}
            >
              {locations.map((item) => (
                <option key={item} value={item}>
                  {item}
                </option>
              ))}
            </select>
          </div>

          <div className="location-coordinates">
            <span>
              LAT <strong>{selectedLocation.latitude.toFixed(4)}</strong>
            </span>

            <span>
              LNG <strong>{selectedLocation.longitude.toFixed(4)}</strong>
            </span>
          </div>

          <div className="demo-badge">DEMO / SIMULATION MODE</div>
        </section>

        <section className="dashboard-grid">
          <div className="map-card card">
            <div className="card-header">
              <div>
                <span className="label">REGIONAL OVERVIEW</span>
                <h3>Northeast India</h3>
              </div>

              <span className="live-pill">● LIVE</span>
            </div>

            <div className="real-map">
              <MapContainer
  center={[25.8, 92.5]}
  zoom={6}
  scrollWheelZoom={true}
  className="leaflet-map"
  whenReady={(event) => {
    setTimeout(() => {
      event.target.invalidateSize();
    }, 500);
  }}
>
                <TileLayer
                  attribution='&copy; OpenStreetMap contributors'
                  url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                />

                <MapController location={location} />

                {locations.map((city) => {
                  const data = locationData[city];
                  const risk = getCurrentRisk(city);
                  const isSelected = city === location;

                  return (
                    <CircleMarker
                      key={city}
                      center={[data.latitude, data.longitude]}
                      radius={isSelected ? 12 : 8}
                      pathOptions={{
                        color: "#ffffff",
                        weight: isSelected ? 4 : 2,
                        fillColor: getRiskColor(risk),
                        fillOpacity: 0.9,
                      }}
                      eventHandlers={{
                        click: () => handleLocationChange(city),
                      }}
                    >
                      <Popup>
                        <div className="map-popup">
                          <strong>{city}</strong>

                          <span className="popup-risk">
                            <i
                              style={{
                                backgroundColor: getRiskColor(risk),
                              }}
                            ></i>

                            {risk} RISK
                          </span>

                          <span>Elevation: {data.elevation} m</span>

                          <span>
                            Coordinates: {data.latitude.toFixed(3)},{" "}
                            {data.longitude.toFixed(3)}
                          </span>
                        </div>
                      </Popup>
                    </CircleMarker>
                  );
                })}
              </MapContainer>
            </div>

            <div className="map-selected">
              <div>
                <span className="label">SELECTED LOCATION</span>
                <strong>{location}</strong>
              </div>

              <div
                className={`selected-risk ${
                  result?.risk_level?.toLowerCase() ||
                  selectedLocation.risk.toLowerCase()
                }`}
              >
                {result?.risk_level || selectedLocation.risk}
              </div>
            </div>

            <div className="map-legend">
              <span>
                <i className="legend low"></i>
                Low
              </span>

              <span>
                <i className="legend moderate"></i>
                Moderate
              </span>

              <span>
                <i className="legend high"></i>
                High
              </span>

              <span>
                <i className="legend critical"></i>
                Critical
              </span>
            </div>
          </div>

          <div className={`risk-card card ${riskClass}`}>
            <span className="label">CURRENT AI RISK ASSESSMENT</span>

            {result ? (
              <>
                <div className="risk-score">
                  {result.risk_score}
                  <small>/100</small>
                </div>

                <div className={`risk-level ${riskClass}`}>
                  {result.risk_level}
                </div>

                <p className="risk-description">
                  AI-estimated landslide probability
                </p>

                <div className="probability">
                  <div className="probability-header">
                    <span>Risk Probability</span>

                    <strong>
                      {(result.confidence * 100).toFixed(1)}%
                    </strong>
                  </div>

                  <div className="progress">
                    <div
                      style={{
                        width: `${Math.min(
                          Math.max(result.confidence * 100, 0),
                          100
                        )}%`,
                      }}
                    ></div>
                  </div>
                </div>

                <div className="risk-location">
                  <span>Monitoring</span>
                  <strong>{location}</strong>
                </div>
              </>
            ) : (
              <div className="no-result">
                <div className="risk-placeholder">—</div>

                <div className="risk-level waiting">
                  AWAITING ANALYSIS
                </div>

                <p>
                  Enter environmental conditions and run the AI prediction.
                </p>

                <div className="risk-location">
                  <span>Selected Location</span>
                  <strong>{location}</strong>
                </div>
              </div>
            )}
          </div>
        </section>

        <section className="card input-card">
          <div className="section-heading">
            <div>
              <span className="label">ENVIRONMENTAL PARAMETERS</span>

              <h3>Sensor & Terrain Data</h3>
            </div>

            <button
              className="predict-button"
              onClick={predictRisk}
              disabled={loading}
            >
              {loading ? "ANALYZING..." : "⚡ PREDICT RISK"}
            </button>
          </div>

          <div className="input-grid">
            <Input
              label="Rainfall — 1 Hour"
              unit="mm"
              value={form.rainfall_1h}
              onChange={(v) => updateField("rainfall_1h", v)}
            />

            <Input
              label="Rainfall — 24 Hours"
              unit="mm"
              value={form.rainfall_24h}
              onChange={(v) => updateField("rainfall_24h", v)}
            />

            <Input
              label="Rainfall — 7 Days"
              unit="mm"
              value={form.rainfall_7d}
              onChange={(v) => updateField("rainfall_7d", v)}
            />

            <Input
              label="Soil Moisture"
              unit="0–1"
              step="0.01"
              value={form.soil_moisture}
              onChange={(v) => updateField("soil_moisture", v)}
            />

            <Input
              label="Slope"
              unit="degrees"
              value={form.slope}
              onChange={(v) => updateField("slope", v)}
            />

            <Input
              label="Elevation"
              unit="meters"
              value={form.elevation}
              onChange={(v) => updateField("elevation", v)}
            />

            <Input
              label="Historical Events"
              unit="events"
              value={form.historical_events}
              onChange={(v) => updateField("historical_events", v)}
            />

            <Input
              label="NDVI Change"
              unit="index"
              step="0.01"
              value={form.ndvi_change}
              onChange={(v) => updateField("ndvi_change", v)}
            />
          </div>

          {error && <div className="error">{error}</div>}
        </section>

        <section className="bottom-grid">
          <div className="card alert-card">
            <div className="card-header">
              <div>
                <span className="label">EARLY WARNING</span>
                <h3>Alert Status</h3>
              </div>

              <span className="alert-icon">⚠</span>
            </div>

            {result && result.risk_level !== "LOW" ? (
              <div className="alert-message">
                <strong>{result.risk_level} RISK DETECTED</strong>

                <p>
                  Environmental conditions indicate an elevated potential
                  for landslide activity in {location}.
                </p>
              </div>
            ) : (
              <div className="safe-message">
                <strong>Monitoring Active</strong>

                <p>
                  No active warning generated. Run a prediction to evaluate
                  current conditions.
                </p>
              </div>
            )}
          </div>

          <div className="card system-card">
            <span className="label">AI SYSTEM</span>

            <h3>Prediction Engine</h3>

            <div className="system-row">
              <span>FastAPI Backend</span>
              <strong className="online">ONLINE</strong>
            </div>

            <div className="system-row">
              <span>ML Model</span>
              <strong className="online">READY</strong>
            </div>

            <div className="system-row">
              <span>Map Service</span>
              <strong className="online">ONLINE</strong>
            </div>

            <div className="system-row">
              <span>Monitoring Mode</span>
              <strong>SIMULATION</strong>
            </div>
          </div>
        </section>

        <footer>
          LandslideGuard • AI-Based Early Warning & Landslide Risk Monitoring
          System • NER
        </footer>
      </main>
    </div>
  );
}

function Input({ label, unit, value, onChange, step = "1" }) {
  return (
    <label className="input-field">
      <span>{label}</span>

      <div className="input-wrapper">
        <input
          type="number"
          step={step}
          value={value}
          onChange={(e) => onChange(e.target.value)}
        />

        <small>{unit}</small>
      </div>
    </label>
  );
}

export default App;