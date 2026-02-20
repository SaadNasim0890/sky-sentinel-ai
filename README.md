# 🛫 Airspace Copilot

**Airspace Copilot** is a cutting-edge, AI-powered airspace monitoring and traveler assistance system. It leverages **Agentic AI** (CrewAI) and the **Model Context Protocol (MCP)** to provide real-time flight tracking, safety anomaly detection, and personalized passenger support.

## 🌟 Features

- **🌍 Traveler Assistant**: check real-time flight status, location, and speed simply by asking an AI agent.
- **🛡️ Ops Dashboard**: Triggers global safety scans to detect anomalies like high-speed violations or stall risks.
- **🤖 Multi-Agent System**:
  - **Ops Analyst**: Veteran ATC monitoring for safety violations.
  - **Traveler Support**: Friendly agent assisting passengers.
- **🔌 MCP Integration**: Uses a FastMCP server to decouple data access from agent logic.
- **📊 Interactive UI**: Built with Streamlit for a premium, responsive experience.

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **AI/LLM**: [CrewAI](https://crewai.com/), [Groq](https://groq.com/) (Llama 3 70B)
- **Backend/Tools**: [Model Context Protocol (MCP)](https://modelcontextprotocol.io/), FastMCP
- **Data Source**: JSON-based flight data (simulating ADS-B feeds)

## 📂 Project Structure

```
AirspaceCopilot/
├── agents/             # CrewAI Agent definitions and tasks
│   ├── crew.py         # Agent and Task logic
│   └── tools.py        # Tools connecting to MCP
├── mcp_server/         # MCP Server implementation
│   └── server.py       # Exposes flight data as MCP tools
├── shared_data/        # Shared resources (e.g., flight.json)
├── app.py              # Main Streamlit Application
└── .env                # API Keys
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Groq API Key](https://console.groq.com/)

### Installation

1. **Clone the repository** (Recommended Name: `sky-sentinel-ai`):
   ```bash
   git clone https://github.com/yourusername/sky-sentinel-ai.git
   cd sky-sentinel-ai
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r agents/requirements.txt
   pip install -r mcp_server/requirements.txt
   pip install streamlit
   ```

3. **Configure Environment**:
   Create a `.env` file in the root directory:
   ```bash
   GROQ_API_KEY=your_groq_api_key_here
   ```

### Running the Application

You need to run the **MCP Server** and the **Streamlit App**.

1. **Start the App** (The MCP server is initialized by the tools, or can be run separately if configured for remote):
   ```bash
   streamlit run app.py
   ```

   *Note: Ensure your `flights.json` is populated in `shared_data/` for data to appear.*

## 💡 Usage

- **Traveler Tab**: Enter a callsign (e.g., `AXB1238`) to get a status update.
- **Ops Tab**: Click "Run Global Scan" to let the Ops Analyst agent audit the airspace for safety issues.

## 🤝 Contributing

Contributions are welcome! Please fork the repo and submit a PR.

## 📄 License

MIT License
