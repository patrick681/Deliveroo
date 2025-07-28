import { useState } from "react";
import { useLocation } from 'react-router-dom';


export default function CreateParcelPage() {
  const location = useLocation();
  const { pickup, dropoff } = location.state || {};

  const [form, setForm] = useState({
    sender: "",
    recipient: "",
    origin: "",
    destination: "",
    weight: "",
  });

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    console.log("Parcel submitted:", form);
    // Later: Send this to backend using fetch/axios
  };

  return (
    <div className="p-6 max-w-xl mx-auto bg-white shadow-md rounded">
      <h2 className="text-2xl font-bold mb-4">Create Parcel Order</h2>
      <form onSubmit={handleSubmit} className="space-y-4">
        {["sender", "recipient", "origin", "destination", "weight"].map((field) => (
          <div key={field}>
            <label className="block capitalize">{field}</label>
            <input
              type="text"
              name={field}
              value={form[field]}
              onChange={handleChange}
              className="w-full border p-2 rounded"
              required
            /><p><strong>Pickup:</strong> {pickup?.name}</p>
      <p><strong>Dropoff:</strong> {dropoff?.name}</p>
          </div>
        ))}
        <button type="submit" className="bg-blue-500 text-white px-4 py-2 rounded">
          Submit
        </button>
      </form>
    </div>
  );
}
