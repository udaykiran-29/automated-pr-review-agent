import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from github_connector import get_pr_details

# 1. Load Environment Variables
load_dotenv()

google_key = os.getenv("GOOGLE_API_KEY")
if not google_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# 2. Configure the LLM
# WE FIX THE MODEL NAME HERE.
# We use "openai/" prefix to tell CrewAI how to talk, but we point 
# the base_url to Google. We use 'gemini-2.0-flash' which is in your list.
gemini_llm = LLM(
    model="openai/gemini-2.0-flash", 
    api_key=google_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# 3. Define the Agents
coder_agent = Agent(
    role="Senior Software Engineer",
    goal="Ensure code quality, efficient logic, and clean syntax.",
    backstory="You are a veteran programmer with 15 years of experience. You hate dirty code and inefficient algorithms. You spot bugs instantly.",
    llm=gemini_llm, 
    allow_delegation=False
)

security_agent = Agent(
    role="Security Analyst",
    goal="Identify security vulnerabilities, hardcoded secrets, and unsafe data handling.",
    backstory="You are a paranoid security expert. You look for SQL injection, exposed API keys, and weak logic that hackers could exploit.",
    llm=gemini_llm,
    allow_delegation=False
)

# 4. Define the Tasks
def analyze_pr(pr_url):
    print(f"\n🔍 Fetching PR Data for: {pr_url}...\n")
    
    # Get the Diff using our previous script
    pr_diff = get_pr_details(pr_url)
    
    if not pr_diff:
        return "Error: Could not fetch PR data."

    # Task 1: General Code Review
    task1 = Task(
        description=f"""
        Analyze the following GitHub PR Diff. 
        Focus on:
        1. Logic errors or bugs.
        2. Code readability and style (naming conventions).
        3. Performance improvements.
        
        PR DIFF:
        {pr_diff}
        """,
        expected_output="A structured list of code improvements and bug fixes.",
        agent=coder_agent
    )

    # Task 2: Security Audit
    task2 = Task(
        description=f"""
        Analyze the following GitHub PR Diff for security risks.
        Focus on:
        1. Hardcoded API keys or secrets.
        2. Injection vulnerabilities (SQL/XSS).
        3. Unsafe user input handling.
        
        PR DIFF:
        {pr_diff}
        """,
        expected_output="A bulleted list of security concerns. If none, state 'No security issues found'.",
        agent=security_agent
    )

    # 5. Create the Crew
    crew = Crew(
        agents=[coder_agent, security_agent],
        tasks=[task1, task2],
        verbose=True,
        process=Process.sequential
    )

    print("\n🚀 Agents are starting their review...\n")
    result = crew.kickoff()
    return result

# --- RUNNER ---
if __name__ == "__main__":
    url = input("Enter GitHub PR URL to review: ")
    final_report = analyze_pr(url)
    
    print("\n\n########################")
    print("## FINAL AGENT REPORT ##")
    print("########################\n")
    print(final_report)