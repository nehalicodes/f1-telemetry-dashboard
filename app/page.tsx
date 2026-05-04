"use client";

import { useEffect, useState } from "react";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  CartesianGrid
} from "recharts";

export default function Home() {
  // ⭐ 1. State variables
  const [data, setData] = useState([]);
  const [driver, setDriver] = useState("VER");

  // ⭐ 2. Fetch telemetry when driver changes
  useEffect(() => {
    const fetchTelemetry = async () => {
      try {
        const res = await fetch(`http://localhost:8000/telemetry/${driver}`);
        const t = await res.json();

        const merged = t.distance.map((d: number, i: number) => ({
          distance: d,
          speed: t.speed[i],
          throttle: t.throttle[i],
          brake: t.brake[i],
          gear: t.gear[i],
        }));

        setData(merged);
      } catch (error) {
        console.error("Error fetching telemetry:", error);
      }
    };

    fetchTelemetry();
  }, [driver]);

  // ⭐ 3. UI + Chart
  return (
    <main style={{ padding: 24 }}>
      <h1>F1 Telemetry Dashboard</h1>

      {/* Driver input */}
      <label>
        Driver Code:{" "}
        <input
          value={driver}
          onChange={(e) => setDriver(e.target.value.toUpperCase())}
          style={{ marginLeft: 8 }}
        />
      </label>

      <div style={{ marginTop: 40 }}>
        <h2>Speed vs Distance</h2>

        <LineChart width={900} height={400} data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="distance" />
          <YAxis />
          <Tooltip />
          <Legend />

          <Line
            type="monotone"
            dataKey="speed"
            stroke="#ff0000"
            dot={false}
            strokeWidth={2}
          />
        </LineChart>
      </div>
    </main>
  );
}
