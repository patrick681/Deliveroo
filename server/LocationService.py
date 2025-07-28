# server/LocationService.py
import os
import osmnx as ox
import networkx as nx
from geopy.geocoders import Nominatim

GRAPH_PATH = "nairobi.graphml"

# Step 1: Load from file or download once


def load_graph():
    if os.path.exists(GRAPH_PATH):
        print("✅ Loading Nairobi graph from file...")
        G = ox.load_graphml(GRAPH_PATH)
    else:
        print("⬇️  Downloading Nairobi road network...")
        G = ox.graph_from_place(
            "Nairobi, Kenya", network_type="drive", simplify=True)
        ox.save_graphml(G, GRAPH_PATH)
        print("✅ Saved graph to file for future use.")
    return G


# Step 2: Load graph and geocoder (only once)
G = load_graph()
geolocator = Nominatim(user_agent="parcel_delivery")

# Step 3: Reusable distance function


def get_road_distance(pickup, dropoff):
    try:
        loc1 = geolocator.geocode(f"{pickup}, Nairobi, Kenya")
        loc2 = geolocator.geocode(f"{dropoff}, Nairobi, Kenya")

        if not loc1 or not loc2:
            return {"error": "Invalid location name(s)"}

        node1 = ox.distance.nearest_nodes(G, loc1.longitude, loc1.latitude)
        node2 = ox.distance.nearest_nodes(G, loc2.longitude, loc2.latitude)

        length_m = nx.shortest_path_length(G, node1, node2, weight="length")
        return {
            "pickup": pickup,
            "dropoff": dropoff,
            "distance_km": round(length_m / 1000, 2)
        }

    except Exception as e:
        return {"error": str(e)}
