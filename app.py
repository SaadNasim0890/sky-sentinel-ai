import streamlit as st
import os
import json
from datetime import datetime
from agents.crew import run_anomaly_check, run_passenger_query

# Page config
st.set_page_config(
    page_title="Airspace Copilot",
    page_icon="🛫",
    layout="wide"
)

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #0068c9;
        color: white;
    }
    .report-card {
        padding: 20px;
        border-radius: 10px;
        background-color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🛫 Airspace Copilot")
    st.markdown("---")
    st.info("System Status: **ACTIVE**")
    
    # Show Last Sync (from flights.json timestamp)
    stats_placeholder = st.empty()
    
    if os.path.exists("shared_data/flights.json"):
        mtime = os.path.getmtime("shared_data/flights.json")
        last_sync = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d %H:%M:%S')
        stats_placeholder.markdown(f"**Last Data Sync:**\n{last_sync}")
    
    st.markdown("---")
    st.markdown("Built with **CrewAI** & **MCP**")

# Main Content
st.title("Real-Time Airspace Monitor")

tab1, tab2 = st.tabs(["🌍 Traveler Assistant", "📟 Ops Dashboard"])

with tab1:
    st.header("Search for a Flight")
    st.write("Find out where your plane is and if there are any airspace notices.")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        callsign = st.text_input("Enter Callsign (e.g. AXB1238)", placeholder="AXB1238").upper().strip()
    with col2:
        st.write("") # Spacer
        search_btn = st.button("Query Agent")
    
    if search_btn:
        if callsign:
            with st.spinner(f"Agent is checking flight {callsign}..."):
                try:
                    # Note: We use the passenger query which involves A2A interaction
                    result = run_passenger_query(callsign)
                    st.markdown("### Agent Response")
                    st.write(result.raw)
                except Exception as e:
                    st.error(f"Agent Encountered an Error: {str(e)}")
        else:
            st.warning("Please enter a callsign.")

with tab2:
    st.header("Ops Safety Scan")
    st.write("Trigger a global scan for anomalies and safety violations.")
    
    if st.button("🚀 Run Global Scan"):
        with st.spinner("Ops Analyst is scanning the sky..."):
            try:
                result = run_anomaly_check()
                st.markdown("### Safety Report")
                st.markdown(f"<div class='report-card'>{result.raw}</div>", unsafe_allow_html=True)
            except Exception as e:
                st.error(f"Scan failed: {str(e)}")
    
    st.markdown("---")
    st.subheader("Current Statistics")
    # Quick reveal of the flights.json data
    if os.path.exists("shared_data/flights.json"):
        try:
            with open("shared_data/flights.json", "r") as f:
                data = json.load(f)
            flights_list = data.get("flights", data)
            if not isinstance(flights_list, list):
                flights_list = []
                
            st.metric("Total Flights Tracked", len(flights_list))
            
            # Display a scrollable table of all flights
            st.write("Current Air Traffic (Live Data):")
            st.dataframe([{
                "Callsign": f.get("callsign"),
                "Origin": f.get("origin_country"),
                "Altitude": f.get("alt"),
                "Velocity": f.get("velocity"),
                "On Ground": f.get("on_ground")
            } for f in flights_list], use_container_width=True)
            
            st.info("💡 Note: The AI Scan is limited to the top 10 results to stay within Groq's high-speed API limits. You can see the full list here in the table.")
        except:
            st.error("Could not read flight data.")
