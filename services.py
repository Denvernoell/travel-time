import httpx
import os
from pint import UnitRegistry

class OSRMService:
    """Service for interacting with the OSRM API."""
    def __init__(self, base_url=None):
        self.base_url = base_url or os.getenv("OSRM_URL", "https://router.project-osrm.org")
        self.client = httpx.Client()


    def route(self, start, end, profile="driving", **params):
        """
        Get route between start and end coordinates.
        start, end: [lon, lat]
        profile: 'driving', 'walking', 'cycling', etc.
        params: extra OSRM API params
        """
        coords = f"{start[0]},{start[1]};{end[0]},{end[1]}"
        url = f"{self.base_url}/route/v1/{profile}/{coords}"
        default_params = {"overview": "full", "geometries": "geojson", "steps": "true"}
        default_params.update(params)
        resp = self.client.get(url, params=default_params)
        resp.raise_for_status()
        return resp.json()

    def table(self, coordinates, profile="driving", sources=None, destinations=None, annotations="duration", **params):
        """
        Call the OSRM Table service to get duration/distance matrices.
        coordinates: list of [lon, lat] pairs
        profile: 'driving', 'walking', 'cycling', etc.
        sources: list of indices (optional)
        destinations: list of indices (optional)
        annotations: 'duration', 'distance', or both (comma-separated)
        params: extra OSRM API params
        """
        coord_str = ";".join([f"{lon},{lat}" for lon, lat in coordinates])
        url = f"{self.base_url}/table/v1/{profile}/{coord_str}"
        query = {"annotations": annotations}
        if sources is not None:
            query["sources"] = ";".join(map(str, sources))
        if destinations is not None:
            query["destinations"] = ";".join(map(str, destinations))
        query.update(params)
        resp = self.client.get(url, params=query)
        resp.raise_for_status()
        return resp.json()

    def close(self):
        self.client.close()

# Example stub classes for other services:

class SupabaseService:
    """Service for interacting with Supabase (user management, DB)."""
    def __init__(self, url=None, anon_key=None):
        self.url = url or os.getenv("SUPABASE_URL")
        self.anon_key = anon_key or os.getenv("SUPABASE_ANON_KEY")
        # Initialize your supabase client here (e.g., with supabase-py)

    # Add methods for auth, CRUD, etc.

class FastHTMLService:
    """Service for rendering FastHTML templates."""
    def __init__(self, template_dir="templates"):
        self.template_dir = template_dir
        # Initialize your template engine here

    # Add methods for rendering, sanitizing, etc.

class PolarsService:
    """Service for data processing with Polars/Arrow."""
    def __init__(self):
        # Import polars/pyarrow as needed
        self.ureg = UnitRegistry()

    def meters_to_miles(self, meters):
        """Convert meters to miles using Pint."""
        return (meters * self.ureg.meter).to(self.ureg.mile).magnitude

    # Add methods for data loading, processing, etc.
