import React, { useEffect, useState } from "react";
import axios from "axios";

const ResultsPage = () => {
  const [results, setResults] = useState({});

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/results")
      .then((res) => setResults(res.data.latest_results))
      .catch((err) => console.error("Error fetching results:", err));
  }, []);

  return (
    <div className="p-6">
      <h2 className="text-xl font-bold mb-4">AI Results</h2>
      <div className="space-y-4">
        {Object.entries(results).map(([file, data], idx) => (
          <div key={idx} className="border p-4 rounded shadow">
            <h3 className="font-semibold">{file}</h3>
            <p>🧠 Detection: {data.detection.object} ({data.detection.confidence})</p>
            <p>⚠️ Defect: {data.defect_analysis.defect} ({data.defect_analysis.confidence})</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ResultsPage;
