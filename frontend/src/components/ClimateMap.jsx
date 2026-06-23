import { useEffect, useState } from "react";
import {
  MapContainer,
  TileLayer,
  CircleMarker,
  Popup
} from "react-leaflet";

import "leaflet/dist/leaflet.css";

function ClimateMap() {
  const [locations, setLocations] = useState([]);

  useEffect(() => {
    loadMapData();
  }, []);

  const loadMapData = async () => {
    setLocations([
      {
        id: 1,
        name: "Mumbai",
        latitude: 19.076,
        longitude: 72.8777,
        risk: 78
      },
      {
        id: 2,
        name: "Delhi",
        latitude: 28.6139,
        longitude: 77.209,
        risk: 85
      },
      {
        id: 3,
        name: "Chennai",
        latitude: 13.0827,
        longitude: 80.2707,
        risk: 62
      },
      {
        id: 4,
        name: "Kolkata",
        latitude: 22.5726,
        longitude: 88.3639,
        risk: 55
      }
    ]);
  };

  const getColor = (risk) => {
    if (risk >= 80) return "#dc2626";
    if (risk >= 60) return "#f97316";
    if (risk >= 40) return "#eab308";
    return "#22c55e";
  };

  return (
    <section className="climate-map-card">
      <h2>Climate Risk Map</h2>

      <MapContainer
        center={[22.9734, 78.6569]}
        zoom={5}
        style={{
          height: "500px",
          width: "100%"
        }}
      >
        <TileLayer
          attribution="© OpenStreetMap contributors"
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {locations.map((location) => (
          <CircleMarker
            key={location.id}
            center={[
              location.latitude,
              location.longitude
            ]}
            radius={12}
            pathOptions={{
              color: getColor(location.risk),
              fillOpacity: 0.8
            }}
          >
            <Popup>
              <div>
                <h4>{location.name}</h4>
                <p>
                  Risk Score: {location.risk}
                </p>
              </div>
            </Popup>
          </CircleMarker>
        ))}
      </MapContainer>
    </section>
  );
}

export default ClimateMap;