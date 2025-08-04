import React, { useState, useEffect } from 'react';

function LocationInput({ label, onLocationSelect }) {
  const [input, setInput] = useState('');
  const [suggestions, setSuggestions] = useState([]);
  const [showDropdown, setShowDropdown] = useState(false);

  useEffect(() => {
    const fetchSuggestions = async () => {
      if (input.length < 2) {
        setSuggestions([]);
        return;
      } 

      try {
        const res = await fetch(`http://localhost:5000/search_locations?q=${encodeURIComponent(input)}`);
        const data = await res.json();
        if (Array.isArray(data)) {
          setSuggestions(data);
          setShowDropdown(true);
        }
      } catch (error) {
        console.error('Autocomplete error:', error);
      }
    };

    const delay = setTimeout(fetchSuggestions, 400); // debounce
    return () => clearTimeout(delay);
  }, [input]);

  const handleSelect = (loc) => {
    setInput(loc.name);
    setShowDropdown(false);
    onLocationSelect(loc);
  };

  return (
    <div className="location-input" style={{ position: 'relative' }}>
      <label>{label}</label>
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onFocus={() => input && setShowDropdown(true)}
        onBlur={() => setTimeout(() => setShowDropdown(false), 200)} // prevent flicker
        placeholder="Search location..."
      />

      {showDropdown && suggestions.length > 0 && (
        <ul className={`dropdown ${showDropdown ? 'show' : ''}`}>
          {suggestions.map((s, index) => (
            <li key={index} onClick={() => handleSelect(s)}>
              {s.name}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default LocationInput;
