import React, { useEffect, useState } from "react";
import axios from "axios";

const StreamsPage = () => {
  const [streams, setStreams] = useState([]);

  useEffect(() => {
    const fetchStreams = async () => {
      try {
        const res = await axios.get("http://127.0.0.1:8000/api/streams");
        setStreams(res.data.active_streams);
      } catch (err) {
        console.error("Failed to fetch streams:", err);
      }
    };

    fetchStreams();
  }, []);

  return (
    <div className="p-6">
      <h2 className="text-xl font-bold mb-4">Active Streams</h2>
      <ul className="list-disc list-inside">
        {streams.map((stream, idx) => (
          <li key={idx}>{stream}</li>
        ))}
      </ul>
    </div>
  );
};

export default StreamsPage;
