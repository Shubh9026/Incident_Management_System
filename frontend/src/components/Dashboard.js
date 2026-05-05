import { useEffect, useState } from "react";
import API from "../api";
import socket from "../socket";
import { useNavigate } from "react-router-dom";

function Dashboard() {
  const [incidents, setIncidents] = useState([]);
  const navigate = useNavigate();

  const fetchIncidents = async () => {
    const res = await API.get("/incidents");
    setIncidents(res.data);
  };

  useEffect(() => {
    fetchIncidents();

    const handleMessage = () => {
      fetchIncidents(); // real-time update
    };

    socket.addEventListener("message", handleMessage);

    return () => {
      socket.removeEventListener("message", handleMessage);
    };
  }, []);

  return (
    <div>
      <h1>🚨 Incident Dashboard</h1>

      {incidents.map(i => (
        <div key={i.id} onClick={() => navigate(`/incident/${i.id}`)}>
          <p>{i.component} - {i.status}</p>
        </div>
      ))}
    </div>
  );
}

export default Dashboard;