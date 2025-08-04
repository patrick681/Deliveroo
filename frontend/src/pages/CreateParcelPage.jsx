import { useState } from "react";
import { useLocation } from 'react-router-dom';
import './CreateParcelPage.css';
import { useEffect } from "react";
import { useNavigate } from "react-router-dom";

export default function CreateParcelPage() {
  const location = useLocation();
  const { pickup, dropoff } = location.state || {};

  const [distance, setDistance] = useState(0);
  const [cost, setCost] = useState(0);

  const navigate = useNavigate();

  const [form, setForm] = useState({
    sender: "",
    recipient: "",
    pickup: "",
    dropoff: "",
    weight: "",
    estimatedCost: "",
  });
  useEffect(() => {
    if (pickup && dropoff) {
      const dist = calculateDistance(pickup.lat, pickup.lng, dropoff.lat, dropoff.lng);
      setDistance(dist.toFixed(2)); // keep 2 decimal places
      setForm((prevForm) => ({
        ...prevForm,
        pickup: pickup.name,
        dropoff: dropoff.name,
      }));
    }
  }, [pickup, dropoff]);
  useEffect(() => {
    if (form.weight && distance) {
      const weight = parseFloat(form.weight);
      const costPerKm = 20; // e.g., KES 20/km
      const costPerKg = 10; // e.g., KES 10/kg
      const totalCost = costPerKm * distance + costPerKg * weight;
      const roundedCost = totalCost.toFixed(2);
      setCost(roundedCost);

      setForm((prevForm) => ({
        ...prevForm,
        estimatedCost: roundedCost,
      }));
    }
  }, [form.weight, distance]);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };
  
  function calculateDistance(lat1, lng1, lat2, lng2) {
    const R = 6371; // Earth radius in km
    const dLat = (lat2 - lat1) * Math.PI / 180;
    const dLng = (lng2 - lng1) * Math.PI / 180;
    const a =
      Math.sin(dLat / 2) ** 2 +
      Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
      Math.sin(dLng / 2) ** 2;
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
    return R * c;
  }
  const handleSubmit = (e) => {
    e.preventDefault();
    console.log("Parcel submitted:", form);
    alert("Parcel order created successfully!");

    navigate('/checkout', { state: { form, distance, cost } });
  };

  return (
    <div>
      <h2>Create Parcel Order</h2>
      <div className="parcel-input-form">
      <form onSubmit={handleSubmit}>
        {["sender", "recipient", "pickup", "dropoff", "weight"].map((field) => (
          <div key={field} id="input-field">
            <label htmlFor={field} id = "input-field label ">
              {field}
            </label>
            <input
              id={field}
              type="text"
              name={field}
              value={form[field]}
              onChange={handleChange}
              required className="input-field"
            />
          </div>
        ))}
        <div className="parcel-details">
          <p><strong>Distance:</strong> {distance} km</p>
          <p><strong>Estimated Cost:</strong> KES {cost}</p>
        </div>
        <button type="submit">
          Submit
        </button>
      </form>
      </div>
      
    </div>
  );
}
