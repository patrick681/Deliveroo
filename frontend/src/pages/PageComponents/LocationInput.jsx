import { useEffect, useRef, useState } from "react";

function LocationInput({ label, onLocationSelect }) {
  const inputRef = useRef(null);
  const [value, setValue] = useState("");

  useEffect(() => {
    if (!window.google) return;

    const autocomplete = new window.google.maps.places.Autocomplete(inputRef.current);
    
    autocomplete.addListener("place_changed", () => {
      const place = autocomplete.getPlace();
      if (place.geometry) {
        const locationData = {
          address: place.formatted_address,
          lat: place.geometry.location.lat(),
          lng: place.geometry.location.lng(),
        };

        setValue(place.formatted_address);
        onLocationSelect(locationData); // Send full object to parent
      }
    });
  }, []);

  const handleChange = (e) => {
    setValue(e.target.value);
    // Optional: Notify parent of text input changes
    // onLocationSelect({ address: e.target.value });
  };

  return (
    <div className="location-input">
      <label>{label}</label>
      <input
        type="text"
        ref={inputRef}
        placeholder={`Enter ${label.toLowerCase()} location`}
        value={value}
        onChange={handleChange}
      />
    </div>
  );
}

export default LocationInput;
