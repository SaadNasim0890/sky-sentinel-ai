import asyncio
import json
from mcp_server.server import mcp

async def test_tools():
    print("Testing MCP Tools...")
    
    # helper to parse mcp result
    def parse_mcp_result(result):
        if not result:
            return []
        
        # FastMCP returns a tuple, first item is the list of content
        content_list = []
        if isinstance(result, tuple) and len(result) > 0:
            content_list = result[0]
        elif isinstance(result, list):
            content_list = result
            
        parsed_items = []
        for content in content_list:
            if hasattr(content, "text"):
                try:
                    data = json.loads(content.text)
                    parsed_items.append(data)
                except:
                    pass
        return parsed_items

    # 1. Test Region Snapshot
    print("\n--- Testing list_region_snapshot ---")
    result = await mcp.call_tool("list_region_snapshot", arguments={
        "min_lat": -90, "max_lat": 90, 
        "min_lon": -180, "max_lon": 180
    })
    
    flights = parse_mcp_result(result)
    print(f"Items found: {len(flights)}")
    
    if flights:
        first_flight = flights[0]
        if isinstance(first_flight, dict):
            callsign = first_flight.get("callsign", "").strip()
            print(f"Sample Flight: {first_flight.get('icao24')} ({callsign})")
            
            # 2. Test Get By Callsign
            if callsign:
                print(f"\n--- Testing get_by_callsign ('{callsign}') ---")
                flight_result = await mcp.call_tool("get_by_callsign", arguments={"callsign": callsign})
                parsed_flight = parse_mcp_result(flight_result)
                
                if parsed_flight:
                    print(f"Flight Details: {parsed_flight[0]}")
        else:
             print(f"Skipping callsign test, item 0 is {type(first_flight)}")

    # 3. Test Anomalies
    print("\n--- Testing list_active_anomalies ---")
    anomalies_result = await mcp.call_tool("list_active_anomalies", arguments={})
    anomalies = parse_mcp_result(anomalies_result)
    
    print(f"Anomalies found: {len(anomalies)}")
    if anomalies and len(anomalies) > 0:
         if isinstance(anomalies[0], dict):
            print(f"First Anomaly: {anomalies[0].get('callsign')} - {anomalies[0].get('anomaly_reason')}")

if __name__ == "__main__":
    asyncio.run(test_tools())
