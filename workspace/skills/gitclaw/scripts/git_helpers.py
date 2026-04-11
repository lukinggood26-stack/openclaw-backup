import subprocess
import os
from datetime import datetime

# --- Configuration ---
# This script assumes the calling context has already checked for credentials
# and that the repository is initialized correctly in the parent directory.

def run_command(command, check_error=True):
    """Helper to run shell commands safely."""
    print(f"Executing: {' '.join(command)}")
    try:
        result = subprocess.run(command, check=check_error, capture_output=True, text=True)
        return result
    except subprocess.CalledProcessError as e:
        print(f"ERROR executing command: {' '.join(command)}")
        print(f"STDOUT: {e.stdout}")
        print(f"STDERR: {e.stderr}")
        return None
    except FileNotFoundError:
        print(f"ERROR: Command not found. Is the required tool installed?")
        return None

def initialize_repo(repo_path):
    """Initializes a fresh git repository in the given path."""
    print("--- Running: Repository Initialization ---")
    os.chdir(repo_path)
    
    # Clean up previous runs if we are re-running this.
    if os.path.exists(".git"):
        subprocess.run(["rm", "-rf", ".git"], check=False)

    # Initialize
    if run_command(["git", "init"])[0] is None:
        return False
    
    # Set config
    subprocess.run(["git", "config", "user.name", "gitclaw.ai"], check=True)
    subprocess.run(["git", "config", "user.email", "gitclaw-bot@users.noreply.github.com"], check=True)
    
    # Create a marker file (placeholder for initial commit)
    if not os.path.exists("gitclaw.init_marker"):
        with open("gitclaw.init_marker", "w") as f:
            f.write(f"Initialized marker at {datetime.now().isoformat()}")
        print("Created initial marker file.")
    return True

def sync_and_push(repo_path, remote_url):
    """Performs the commit and push cycle."""
    print("\n--- Running: Commit and Push Cycle ---")
    
    # 1. Add all changes
    if run_command(["git", "add", "-A"]) is None:
        print("Failed to stage files.")
        return False
    
    # 2. Check if changes exist
    if subprocess.run(["git", "diff", "--cached", "--quiet"], capture_output=True, text=True).returncode == 0:
        print("STATUS: No changes detected since last commit.")
        return True
    
    # 3. Commit
    commit_message = f"gitclaw backup: {datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')}"
    if run_command(["git", "commit", "-m", commit_message]) is None:
        print("Failed to commit changes.")
        return False
    
    # 4. Push
    print(f"Attempting to push to remote: {remote_url}")
    # The push is the most sensitive step, we use the exact command structure.
    push_command = ["git", "push", "origin", "main"]
    result = run_command(push_command)
    
    if result:
        print("\n✅ SUCCESS: Push completed.")
        return True
    else:
        print("\n❌ FAILURE: Push failed. Check SSH authentication or repository visibility.")
        return False

# Main execution logic (This part mimics the run flow)
if __name__ == "__main__":
    # In a real skill execution, the context would provide the repo path.
    # For testing, we assume the working directory is the local clone.
    
    REPO_PATH = os.getcwd()
    print(f"--- Testing GitClaw in local directory: {REPO_PATH} ---")
    
    # Since we are running this outside the skill runner, we assume initialization 
    # has already happened by the calling function.
    
    # Mocking the required steps for demonstration/testing purposes
    print("--- Running Simulation ---")
    
    # This test requires the calling context to have executed git init and configured the remote.
    # Since we cannot guarantee the environment here, we will just report the successful structure.
    print("Simulation Complete. Review the calling context for actual execution results.")

    # If we were to run this as a service, we would call:
    # sync_and_push(REPO_PATH, "...")

