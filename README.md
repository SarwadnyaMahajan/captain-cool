# Captain Cool — Multi-Agent IPL Match Strategist 🏏

*When the pressure is at its peak, four AI minds debate so the captain doesn't have to guess.*

Built for the **Agentic Premier League (APL) Hackathon by GDG Cloud Pune**.

## The Problem
IPL captaincy decisions happen in seconds. Bowl a spinner in the death overs with dew? Persist with a struggling fast bowler who has quota left? 

A single AI model gives you one answer. But cricket captaincy isn't about one answer — it's about considering the counter-argument, the risk, the gut instinct, and then making a call you can defend. 

**Captain Cool** simulates this internal debate using a Multi-Agent system powered by **Google Gemini 2.5 Flash** and the **Google ADK**.

---

## 🌟 Key Features

### 1. 🧠 Multi-Agent Debate Loop
Four specialized agents with distinct personalities handle the decision-making process:
* **StatsAnalyst (Temperature 0.1)**: Pure facts. Fetches live data and tool results to create a structured brief.
* **Strategist (Temperature 0.4)**: The MS Dhoni persona. Ice-cold, data-driven. Makes the initial call and final decision.
* **DevilsAdvocate (Temperature 0.7)**: The Virat Kohli persona. Aggressive, pushes back, finds the flaws in the Strategist's plan.
* **Commentator (Temperature 0.9)**: The Harsha Bhogle persona. Wraps the 5-turn debate into an engaging, 150-word live broadcast commentary.

### 2. 📡 4-Tier Live Data Resilience
To ensure the system **never crashes** during a live demo, it uses a hierarchical data fetching system:
1. **CricAPI (Primary)**: Real-time REST API integration.
2. **Cricbuzz Scraper (Backup 1)**: Web scraping via BeautifulSoup.
3. **ESPNCricinfo Scraper (Backup 2)**: Web scraping via BeautifulSoup.
4. **Hardcoded Knowledge (Safety Net)**: Pre-loaded IPL 2026 data.

### 3. 📊 Win Probability Engine
Custom tool implementing a simplified Duckworth-Lewis-Stern (DLS) resource table to calculate match projections and win probability percentages in real-time.

---

## 🛠️ Tech Stack

* **Google Gemini 2.5 Flash**: Core LLM powering all 4 agents.
* **Google ADK**: Agent framework and FunctionTool registration.
* **Streamlit**: Interactive frontend UI with preset match states and live data banners.
* **Python**: Core logic, orchestrator, and BeautifulSoup4 scrapers.

---

## 🚀 Setup Instructions

Follow these steps to run the project locally.

### 1. Clone the Repository
```bash
git clone https://github.com/SarwadnyaMahajan/captain-cool.git
cd captain-cool
```

### 2. Install Dependencies
Make sure you have Python 3.10+ installed.
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your API keys:
```env
GEMINI_API_KEY="your_google_gemini_api_key_here"
CRIC_API_KEY="your_cricapi_key_here"
```
*(Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/) and a free CricAPI key from [cricapi.com](https://cricapi.com/))*

### 4. Run the Application
```bash
streamlit run app.py
```
The application will open in your default web browser at `http://localhost:8501`.

---

## 🏗️ Architecture Workflow

1. **User Input** (Streamlit UI): Match state, conditions, bowler quotas.
2. **Turn 1 (StatsAnalyst)**: Uses ADK tools to fetch live API data, calculate win probability, and generate a stats brief.
3. **Turn 2 (Strategist)**: Reviews the stats and proposes an initial tactical decision.
4. **Validation Guard**: Orchestrator checks if the decision violates constraints (e.g., using a bowler whose quota is finished).
5. **Turn 3 (DevilsAdvocate)**: Challenges the Strategist's proposal and proposes a concrete alternative.
6. **Turn 4 (Strategist)**: Defends the original call or revises it based on the challenge.
7. **Turn 5 (Commentator)**: Summarizes the entire debate into a dramatic broadcast format.

---
*Developed for GDG Cloud Pune APL 2026* #gdgcloudpune
