from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import analyze_pr

# 1. Initialize the API
app = FastAPI(
    title="AI Pull Request Reviewer",
    description="An automated agent that reviews GitHub PRs using CrewAI and Gemini.",
    version="1.0"
)

# 2. Define the Request Format
class PRRequest(BaseModel):
    github_url: str

# 3. Define the Endpoint
@app.post("/review")
def review_pr(request: PRRequest):
    """
    Takes a GitHub PR URL, analyzes the code changes, and returns a review.
    """
    try:
        print(f"Received request for: {request.github_url}")
        
        # Call the agent we built in Phase 3
        result = analyze_pr(request.github_url)
        
        return {
            "status": "success",
            "pr_url": request.github_url,
            "review": str(result)  # Convert CrewOutput to string
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 4. Root Endpoint (Health Check)
@app.get("/")
def health_check():
    return {"status": "active", "message": "PR Review Agent is running!"}