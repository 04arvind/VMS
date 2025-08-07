import React, { useEffect, useState } from "react";
import axios from "axios";

const AlertsPage = () => {
  const [alerts, setAlerts] = useState({});

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/alerts")
      .then((res) => setAlerts(res.data.alerts))
      .catch((err) => console.error("Error fetching alerts:", err));
  }, []);

  return (
    <div className="p-6">
      <h2 className="text-xl font-bold mb-4">Alerts</h2>
      {Object.keys(alerts).length === 0 ? (
        <p>No alerts found.</p>
      ) : (
        Object.entries(alerts).map(([file, data], idx) => (
          <div key={idx} className="border p-4 rounded shadow">
            <h3 className="font-semibold">{file}</h3>
            <p>🧠 Detection: {data.detection.object} ({data.detection.confidence})</p>
            <p>⚠️ Defect: {data.defect_analysis.defect} ({data.defect_analysis.confidence})</p>
          </div>
        ))
      )}
    </div>
  );
};

export default AlertsPage;
