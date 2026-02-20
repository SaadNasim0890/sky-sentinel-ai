import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from agents.tools import list_region_snapshot, get_by_callsign, list_active_anomalies

# Load environment variables
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found in .env")

# Use Groq with llama-3.3-70b-versatile
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    max_tokens=1500
)

# --- Agents ---

ops_analyst = Agent(
    role='Ops Analyst',
    goal='Monitor airspace for safety anomalies and generate regional reports.',
    backstory="""You are a veteran Air Traffic Controller with 20 years of experience. 
    You have an eagle eye for safety violations.""",
    verbose=True,
    allow_delegation=False,
    llm=llm,
    max_rpm=10,
    tools=[list_region_snapshot, list_active_anomalies]
)

traveler_support = Agent(
    role='Traveler Support',
    goal='Assist passengers with real-time flight status and details.',
    backstory="""You are a helpful and polite Customer Service Agent for an airline. 
    You help anxious travelers find out where specific planes are.""",
    verbose=True,
    allow_delegation=False,
    llm=llm,
    max_rpm=10,
    tools=[get_by_callsign, list_active_anomalies]
)

# --- Common Tasks ---

def create_anomaly_scan_task():
    return Task(
        description="Use list_active_anomalies to find anomalous flights. Then use list_region_snapshot with min_lat=-90, max_lat=90, min_lon=-180, max_lon=180 to count total traffic. Write a Safety Report.",
        agent=ops_analyst,
        expected_output="A Safety Report listing anomaly flights and total traffic count."
    )

def create_flight_check_task(callsign: str):
    return Task(
        description=f"Use get_by_callsign to find flight {callsign}. Report its location, altitude, and speed. Also use list_active_anomalies to check for any safety risks.",
        agent=traveler_support,
        expected_output=f"A friendly status update for flight {callsign} with safety context."
    )

# --- Crew Runner ---

def run_anomaly_check():
    """Run a pure Ops task"""
    crew = Crew(
        agents=[ops_analyst],
        tasks=[create_anomaly_scan_task()],
        process=Process.sequential,
        verbose=True,
        max_rpm=15
    )
    result = crew.kickoff()
    return result

def run_passenger_query(callsign: str):
    """Run a traveler query"""
    crew = Crew(
        agents=[traveler_support],
        tasks=[create_flight_check_task(callsign)],
        process=Process.sequential,
        verbose=True,
        max_rpm=15
    )
    result = crew.kickoff()
    return result

if __name__ == "__main__":
    print("## Starting Airspace Copilot Crew ##")
    print(run_passenger_query("AXB1238"))
