import os
from github import Github
from github import Auth
from dotenv import load_dotenv

# Load the .env file to get the GITHUB_TOKEN
load_dotenv()

def get_pr_details(pr_url):
    """
    Fetches the code changes from a GitHub PR URL.
    """
    # 1. Authenticate with GitHub
    github_token = os.getenv("GITHUB_TOKEN")
    if not github_token:
        raise ValueError("GITHUB_TOKEN not found in .env file")
    
    from github import Auth # Add this to imports at the top if missing
    
    auth = Auth.Token(github_token)
    g = Github(auth=auth)

    try:
        # 2. Parse the URL to get owner, repo, and PR number
        # Example URL: https://github.com/owner/repo/pull/1
        parts = pr_url.strip("/").split("/")
        owner = parts[-4]
        repo_name = parts[-3]
        pr_number = int(parts[-1])

        # 3. Fetch the Repository and Pull Request objects
        repo = g.get_repo(f"{owner}/{repo_name}")
        pr = repo.get_pull(pr_number)
        
        pr_title = pr.title
        pr_desc = pr.body
        
        print(f"✅ Connected to PR: {pr_title}")

        # 4. Get the 'Diff' (The actual code changes)
        # We iterate through files to get the 'patch' (the +/- lines)
        files = pr.get_files()
        formatted_diff = f"PR Title: {pr_title}\nPR Description: {pr_desc}\n\n--- CODE CHANGES ---\n"

        for file in files:
            # We generally skip deleted files or huge lock files to save AI tokens
            if file.status == "removed" or file.filename.endswith(".lock"):
                continue
            
            formatted_diff += f"\nFile: {file.filename}\n"
            formatted_diff += f"Status: {file.status}\n"
            # file.patch contains the actual code diff (lines added/removed)
            formatted_diff += f"Changes:\n{file.patch}\n"
            formatted_diff += "-" * 40 + "\n"

        return formatted_diff

    except Exception as e:
        print(f"❌ Error fetching PR: {e}")
        return None

# --- TEST BLOCK ---
# This block only runs if you run this file directly (python github_connector.py)
if __name__ == "__main__":
    # You can replace this with any public PR URL to test
    test_url = input("Enter a GitHub PR URL to test: ")
    diff = get_pr_details(test_url)
    
    if diff:
        print("\n--- SUCCESS! Preview of extracted data: ---\n")
        print(diff[:1000]) # Print first 1000 characters to verify