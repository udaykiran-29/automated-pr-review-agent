# 🤖 Automated AI Pull Request Review Agent

A multi-agent AI system that analyzes GitHub Pull Requests (PRs) for code quality, bugs, and security vulnerabilities. Built with **CrewAI**, **Google Gemini 2.0**, and **FastAPI**.

## 📌 Overview
This tool automates the code review process by:
1.  **Fetching PR Diffs:** connecting to the GitHub API to retrieve code changes.
2.  **Multi-Agent Analysis:** employing two specialized AI agents (Senior Engineer & Security Analyst).
3.  **Generating Reports:** producing structured feedback on logic, performance, and security.

## 🛠️ Tech Stack
* **Orchestration:** CrewAI
* **LLM:** Google Gemini 2.0 Flash (via OpenAI Protocol)
* **API:** FastAPI
* **Integration:** PyGithub

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd pr-review-agent
```
###2. Install Dependencies

```
pip install -r requirements.txt

```
### 3. Configure Environment Keys
Create a .env file in the root directory:
```
GITHUB_TOKEN=ghp_your_github_token_here
GOOGLE_API_KEY=your_gemini_api_key_here
```
### How to Run
```
uvicorn main:app --reload

```
The server will start at http://127.0.0.1:8000.

### Trigger a Review

1.Open the Swagger UI: http://127.0.0.1:8000/docs

2.Use the POST /review endpoint.

3.Enter a GitHub PR URL:
```
{
  "github_url": "[https://github.com/owner/repo/pull/123](https://github.com/owner/repo/pull/123)"
}
```
4.Click Execute to see the AI analysis.

### Agent Architecture
Agent 1 (Senior Software Engineer): Focuses on code style, performance optimization, and logical bugs.

Agent 2 (Security Analyst): Scans for hardcoded secrets, injection attacks, and unsafe data handling.