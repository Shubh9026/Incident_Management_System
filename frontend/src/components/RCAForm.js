import { useState } from "react";
import API from "../api";

function RCAForm({ incidentId }) {
  const [form, setForm] = useState({
    root_cause: "",
    fix: "",
    prevention: "",
    start_time: "",
    end_time: ""
  });

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const submit = async () => {
    try {
      await API.post(`/incident/${incidentId}/rca`, form);
      alert("Incident Closed!");
      window.location.reload();
    } catch (err) {
      alert(err.response.data.detail);
    }
  };

  return (
    <div>
      <h3>Submit RCA</h3>

      <input name="root_cause" placeholder="Root Cause" onChange={handleChange} /><br />
      <input name="fix" placeholder="Fix" onChange={handleChange} /><br />
      <input name="prevention" placeholder="Prevention" onChange={handleChange} /><br />
      <input name="start_time" placeholder="Start Time" onChange={handleChange} /><br />
      <input name="end_time" placeholder="End Time" onChange={handleChange} /><br />

      <button onClick={submit}>Submit</button>
    </div>
  );
}

export default RCAForm;