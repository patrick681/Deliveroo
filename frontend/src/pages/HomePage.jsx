import './HomePage.css';
import LocationInput from './PageComponents/LocationInput';

const handleSubmit = (e) => {
  e.preventDefault();
  console.log("Submitted Pickup:", pickup);
  console.log("Submitted Dropoff:", dropoff);

  // Here you could POST to backend
  // Example: axios.post('/api/parcels', { pickup, dropoff });
};

export default function HomePage() {
  return (
      <div className="landing">
      <h1>Have your delivery done in minutes</h1>
      <LocationInput label="Pickup" onChange={(value) => console.log("Pickup:", value)} />
      <LocationInput label="Dropoff" onChange={(value) => console.log("Dropoff:", value)} />
      <button type="submit" className="submit-button">
        Go
      </button>
      </div>
    );
  }

  