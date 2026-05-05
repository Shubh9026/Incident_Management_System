import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import API from "../api";
import socket from "../socket";
import RCAForm from "./RCAForm";

function IncidentDetail() {
  const { id } = useParams();
  const [incident, setIncident] = useState(null);

  const fetchIncident = async () => {
    const res = await API.get(`/incident/${id}`);
    setIncident(res.data);
  };

  useEffect(() => {
    fetchIncident();

    const handleMessage = () => {
      fetchIncident();
    };

    socket.addEventListener("message", handleMessage);

    return () => {
      socket.removeEventListener("message", handleMessage);
    };
  }, []);

  if (!incident) return <p>Loading...</p>;

  return (
    <div>
      <h2>{incident.component}</h2>
      <p>Status: {incident.status}</p>

      {incident.status !== "CLOSED" && (
        <RCAForm incidentId={id} />
      )}
    </div>
  );
}

export default IncidentDetail;