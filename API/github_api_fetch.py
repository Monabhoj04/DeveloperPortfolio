import urllib.request
import json
from datetime import datetime

USERNAME = "Monabhoj04"
REPO = "DeveloperPortfolio"
USER_URL = f"https://api.github.com/users/{USERNAME}"
REPO_URL = f"https://api.github.com/repos/{USERNAME}/{REPO}"

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode("utf-8"))

user_data = fetch_json(USER_URL)
repo_data = fetch_json(REPO_URL)

report = [
    "==========================================",
    "       GITHUB REST API FETCH REPORT       ",
    "==========================================",
    f"Fetched At      : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
    f"GitHub User     : {user_data.get('login')}",
    f"Profile URL     : {user_data.get('html_url')}",
    f"Public Repos    : {user_data.get('public_repos')}",
    "------------------------------------------",
    f"Repository      : {repo_data.get('full_name')}",
    f"Default Branch  : {repo_data.get('default_branch')}",
    f"Visibility      : {repo_data.get('visibility')}",
    f"Last Pushed At  : {repo_data.get('pushed_at')}",
    "=========================================="
]

output_text = "\n".join(report)
print(output_text)

with open("api_output.txt", "w") as f:
    f.write(output_text + "\n")
