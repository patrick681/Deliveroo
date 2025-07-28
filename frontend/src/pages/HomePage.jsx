// HomePage.jsx
import './HomePage.css';
import React, { useState } from 'react';
import LocationInput from './PageComponents/LocationInput';
import MapComponent from './PageComponents/MapComponent';
import { useNavigate } from 'react-router-dom';


export default function HomePage() {
  const [pickup, setPickup] = useState(null);
  const [dropoff, setDropoff] = useState(null);
  const navigate = useNavigate();


  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (pickup && dropoff) {
      navigate('/create', { state: { pickup, dropoff } });
    } else {
      alert("Please select both pickup and dropoff locations");
    }
  };


  return (
    <div className="landing">
      <h1>Have your delivery done in minutes</h1>
      <form onSubmit={handleSubmit}> 
        <div className='location-inputs'>
        <LocationInput label="Pickup Location" onLocationSelect={setPickup} />
      <LocationInput label="Dropoff Location" onLocationSelect={setDropoff} />
      
      <div>
        <strong>Selected Pickup:</strong> {pickup?.name}
        <br />
        <strong>Selected Dropoff:</strong> {dropoff?.name}
      </div>
    </div>

    <button type="submit" className="submit-button">
      Go
    </button>
      </form>

      {/* <MapComponent pickup={pickup} dropoff={dropoff} /> */}
    </div>
  );

}
