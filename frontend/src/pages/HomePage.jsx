// HomePage.jsx
import './HomePage.css';
import { useState } from 'react';
import LocationInput from './PageComponents/LocationInput';
import { useNavigate } from 'react-router-dom';

// Main HomePage component
export default function HomePage() {
  // State for pickup and dropoff locations
  const [pickup, setPickup] = useState(null);
  const [dropoff, setDropoff] = useState(null);
  const navigate = useNavigate();

  // Handles form submission for delivery request
  const handleSubmit = async (e) => {
    e.preventDefault();
  
    // Validate that both locations are selected
    if (!pickup || !dropoff) {
      alert("Please select both pickup and dropoff locations");
      return;
    }
  
    // Prepare parcel route to send to backend
    const parcelRoute = {
      pickup_address: pickup.name,
      pickup_lat: pickup.lat,
      pickup_lng: pickup.lng || pickup.lon,  // in case it's still 'lon'
      dropoff_address: dropoff.name,
      dropoff_lat: dropoff.lat,
      dropoff_lng: dropoff.lng || dropoff.lon
    };

    try {
      // Send POST request to backend API
      const response = await fetch("http://localhost:5000/parcel-routes", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(parcelRoute),
      });
  
      // Parse response from backend
      const result = await response.json();
  
      if (response.ok) {
        // On success, log and navigate to create-parcel page
        console.log("Parcel saved:", result);
        navigate('/create-parcel', { state: { pickup, dropoff } });
      } else {
        // On error, show error message
        console.error(result.error);
        alert("Error: " + result.error);
      }
    } catch (err) {
      // Handle network errors
      console.error("Network error:", err);
      alert("Server unreachable.");
    }
  };
  

  // Render the landing page UI
  return (
    <div className="landing">
      <div className="landing-card">
        <h1>Have your delivery done in minutes</h1>
        <form onSubmit={handleSubmit}>
          <div className='location-inputs'>
            {/* Location input components for pickup and dropoff */}
            <LocationInput label="Pickup Location" onLocationSelect={setPickup} />
            <LocationInput label="Dropoff Location" onLocationSelect={setDropoff} />
          <div>
            {/* Display selected locations */}
            <strong>Selected Pickup:</strong> {pickup?.name}
            <br />
            <strong>Selected Dropoff:</strong> {dropoff?.name}
          </div>
        </div>
        <button type="submit" className="submit-button">
          Go
        </button>
      </form>
      </div>
    </div>
  );

}
