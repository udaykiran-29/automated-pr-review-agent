# 🤖 Automated AI Pull Request Review Agent

A multi-agent AI system that analyzes GitHub Pull Requests (PRs) for code quality, bugs, and security vulnerabilities. Built with **CrewAI**, **Google Gemini 2.0**, and **FastAPI**.

## 📌 Overview
This tool automates the code review process by:
1.  **Fetching PR Diffs:** Connecting to the GitHub API to retrieve code changes.
2.  **Multi-Agent Analysis:** Employing two specialized AI agents (Senior Engineer & Security Analyst).
3.  **Generating Reports:** Producing structured feedback on logic, performance, and security.

## 📂 Project Structure
```text
pr-review-agent/
├── agent.py             # Defines the CrewAI agents and tasks
├── github_connector.py  # Connects to GitHub to fetch PR diffs
├── main.py              # FastAPI backend server
├── requirements.txt     # Python dependencies
└── README.md            # Documentation
```
🛠️ Tech Stack
Orchestration: CrewAI

LLM: Google Gemini 2.0 Flash (via OpenAI Protocol)

API: FastAPI

Integration: PyGithub

🚀 Setup & Installation
### 1. Clone the Repository
```
git clone https://github.com/udaykiran-29/automated-pr-review-agent
cd pr-review-agent
```
### 2. Create Virtual Environment
```
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```
### 3. Install Dependencies
```
pip install -r requirements.txt
```
### 4. Configure Environment Keys
Create a .env file in the root directory and add your keys:
```
GITHUB_TOKEN=ghp_your_github_token_here
GOOGLE_API_KEY=your_gemini_api_key_here
```
### 🏃‍♂️ How to Run
Start the FastAPI server:
```
uvicorn main:app --reload
```
The server will start at http://127.0.0.1:8000.

### 🧪 Trigger a Review
1.Open the Swagger UI: http://127.0.0.1:8000/docs

2.Click on the POST /review endpoint.

3.Click Try it out.

4.Enter a GitHub PR URL in the JSON body:
```
{
  "github_url": "[https://github.com/facebook/react/pull/35160](https://github.com/facebook/react/pull/35160)"
}
```
5.Click Execute to see the AI analysis.
### 🧠 Agent Architecture
Agent 1 (Senior Software Engineer): Focuses on code style, performance optimization, and logical bugs.

Agent 2 (Security Analyst): Scans for hardcoded secrets, injection attacks, and unsafe data handling.

