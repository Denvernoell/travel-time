# Example: Using httpx to call OSRM API (v5.24.0)
# Requires: pip install httpx
#%%
import httpx

# Example coordinates: [longitude, latitude]
start = [-122.42, 37.78]  # San Francisco
end = [-122.45, 37.91]    # Near Sausalito

# OSRM public demo server (for production, host your own)
base_url = "https://router.project-osrm.org"

# Build the route URL (driving profile)
route_url = f"{base_url}/route/v1/driving/{start[0]},{start[1]};{end[0]},{end[1]}"

# Optional parameters
params = {
    "overview": "full",  # full geometry
    "geometries": "geojson",
    "steps": "true"
}

with httpx.Client() as client:
    response = client.get(route_url, params=params)
    response.raise_for_status()
    data = response.json()
    print("Route distance (meters):", data['routes'][0]['distance'])
    print("Route duration (seconds):", data['routes'][0]['duration'])
    print("First step maneuver:", data['routes'][0]['legs'][0]['steps'][0]['maneuver'])

# References:
# OSRM API v5.24.0 Docs: https://project-osrm.org/docs/v5.24.0/api/#
# httpx Documentation: https://www.python-httpx.org/

# %%
