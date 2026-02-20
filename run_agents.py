import argparse
import sys
from agents.crew import run_anomaly_check, run_passenger_query

def main():
    parser = argparse.ArgumentParser(description="Run Airspace Copilot Agents")
    parser.add_argument("--mode", choices=["scan", "flight"], default="scan", help="Mode: 'scan' for anomalies, 'flight' for specific flight check")
    parser.add_argument("--callsign", type=str, help="Callsign to check (required for 'flight' mode)")
    
    args = parser.parse_args()
    
    if args.mode == "scan":
        print("\n=== STARTING ANOMALY SCAN ===")
        print("Agents: Ops Analyst")
        result = run_anomaly_check()
        print("\n=== SCAN COMPLETE ===")
        print(result)
        
    elif args.mode == "flight":
        if not args.callsign:
            print("Error: --callsign is required for flight mode")
            sys.exit(1)
            
        print(f"\n=== STARTING FLIGHT CHECK: {args.callsign} ===")
        print("Agents: Traveler Support + Ops Analyst")
        result = run_passenger_query(args.callsign)
        print("\n=== QUERY COMPLETE ===")
        print(result)

if __name__ == "__main__":
    main()
