from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import json
import math

# Initialize the MCP Server
mcp = FastMCP("AirspaceCopilot")

# Path to the shared flight data
# We use absolute path to match the Docker setup, or relative if running from project root
DATA_PATH = "c:/Users/hp/Desktop/AirspaceCopilot/shared_data/flights.json"

class Flight(BaseModel):
    icao24: str
    callsign: str
    origin_country: str
    lon: Optional[float] = None
    lat: Optional[float] = None
    alt: Optional[float] = None
    velocity: Optional[float] = None
    true_track: Optional[float] = None
    on_ground: bool

def _read_data() -> List[Dict[str, Any]]:
    """Helper to read the latest flight data from JSON."""
    try:
        with open(DATA_PATH, "r") as f:
            data = json.load(f)
            return data.get("flights", [])
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

@mcp.tool()
def list_region_snapshot(min_lat: float, max_lat: float, min_lon: float, max_lon: float) -> List[Dict[str, Any]]:
    """
    Get a snapshot of flights within a specific geographic region (bounding box).
    
    Args:
        min_lat: Minimum latitude (South)
        max_lat: Maximum latitude (North)
        min_lon: Minimum longitude (West)
        max_lon: Maximum longitude (East)
    """
    flights = _read_data()
    result = []
    
    for f in flights:
        lat = f.get("lat")
        lon = f.get("lon")
        
        if lat is None or lon is None:
            continue
            
        if min_lat <= lat <= max_lat and min_lon <= lon <= max_lon:
            result.append(f)
            
    return result

@mcp.tool()
def get_by_callsign(callsign: str) -> Optional[Dict[str, Any]]:
    """
    Get the latest data for specific flight by its callsign.
    
    Args:
        callsign: The callsign of the flight (e.g., "SAS912", "BAW10")
    """
    flights = _read_data()
    search_term = callsign.strip().upper()
    
    for f in flights:
        f_callsign = f.get("callsign", "").strip().upper()
        if search_term in f_callsign:
            return f
            
    return None

@mcp.tool()
def list_active_anomalies() -> List[Dict[str, Any]]:
    """
    Analyze current flights and return a list of those exhibiting anomalous behavior.
    Anomalies checked:
    1. Low Speed at High Altitude (< 100 m/s at > 10,000m)
    2. Supersonic Ground Speed (> 340 m/s roughly)
    """
    flights = _read_data()
    anomalies = []
    
    for f in flights:
        alt = f.get("alt")
        velocity = f.get("velocity")
        callsign = f.get("callsign", "Unknown")
        
        if alt is None or velocity is None:
            continue
            
        # Logic 1: Too slow for high altitude (Stall risk? Hovering?)
        # 10000m ~ 32000ft. 100m/s ~ 194kts.
        if alt > 10000 and velocity < 100:
            f["anomaly_reason"] = "Low Speed at High Altitude"
            anomalies.append(f)
            continue
            
        # Logic 2: Unusually high speed (Supersonic commercial?)
        if velocity > 340: # Speed of sound is approx 343 m/s
            f["anomaly_reason"] = "Supersonic Speed Detected"
            anomalies.append(f)
            continue
            
    return anomalies

if __name__ == "__main__":
    # Running via `python mcp_server/server.py` runs the MCP server
    mcp.run()
