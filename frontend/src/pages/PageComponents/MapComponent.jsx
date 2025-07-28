// MapComponent.jsx
import React, { useEffect, useRef } from 'react';
import { GoogleMap, LoadScript, Marker } from '@react-google-maps/api';

const containerStyle = {
  width: '100%',
  height: '400px',
};

const defaultCenter = {
  lat: -1.286389,
  lng: 36.817223,
};

function MapComponent({ pickup, dropoff }) {
  const mapRef = useRef(null);

  useEffect(() => {
    if (mapRef.current && pickup) {
      mapRef.current.panTo({ lat: pickup.lat, lng: pickup.lng });
    }
  }, [pickup]);

  return (
    <LoadScript googleMapsApiKey="AIzaSyAWKYkWskPTXZEvivjwI3NUY8OrUW_pS44">
      <GoogleMap
        mapContainerStyle={containerStyle}
        center={pickup || dropoff || defaultCenter}
        zoom={13}
        onLoad={(map) => (mapRef.current = map)}
      >
        {pickup && <Marker position={{ lat: pickup.lat, lng: pickup.lng }} label="P" />}
        {dropoff && <Marker position={{ lat: dropoff.lat, lng: dropoff.lng }} label="D" />}
      </GoogleMap>
    </LoadScript>
  );
}

export default MapComponent;
