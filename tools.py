import asyncio
from crewai.tools import tool
from mcp_server.server import mcp

# Helper to run async MCP calls synchronously for CrewAI
def run_sync(coro):
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    
    if loop.is_running():
        # If we are already in an async loop (unlikely for standard CrewAI but possible)
        # prompt user or handle differently. For now, assume standard sync execution.
        import nest_asyncio
        nest_asyncio.apply()
    
    return loop.run_until_complete(coro)

# --- Tool Definitions ---

@tool("list_region_snapshot")
def list_region_snapshot(min_lat: float, max_lat: float, min_lon: float, max_lon: float):
    """
    Search for flights within a region. DO NOT wrap arguments in a list.
    Args:
        min_lat: Minimum latitude.
        max_lat: Maximum latitude.
        min_lon: Minimum longitude.
        max_lon: Maximum longitude.
    """
    async def _call():
        result = await mcp.call_tool("list_region_snapshot", arguments={
            "min_lat": min_lat, "max_lat": max_lat, 
            "min_lon": min_lon, "max_lon": max_lon
        })
        # Limit to first 10 flights to save tokens
        flights = []
        if isinstance(result, tuple) and len(result) > 0:
            flights = result[0]
        elif isinstance(result, list):
            flights = result
        
        if len(flights) > 10:
             return flights[:10] + [{"note": f"... and {len(flights)-10} more flights hidden to save space."}]
        return flights

    return run_sync(_call())

@tool("get_by_callsign")
def get_by_callsign(callsign: str):
    """
    Get the details for a specific flight by callsign.
    """
    async def _call():
        result = await mcp.call_tool("get_by_callsign", arguments={"callsign": callsign})
        # Unwrap logic
        if isinstance(result, tuple) and len(result) > 0:
            return result[0]
        return result

    return run_sync(_call())

@tool("list_active_anomalies")
def list_active_anomalies(query: str = "all"):
    """
    List flights with safety anomalies like stalling or speeding.
    """
    async def _call():
        result = await mcp.call_tool("list_active_anomalies", arguments={})
        # Unwrap logic
        if isinstance(result, tuple) and len(result) > 0:
            anomalies = result[0]
        elif isinstance(result, list):
            anomalies = result
        else:
            return []
            
        if len(anomalies) > 10:
            return anomalies[:10] + [{"note": "Too many anomalies, showing first 10."}]
        return anomalies

    return run_sync(_call())
