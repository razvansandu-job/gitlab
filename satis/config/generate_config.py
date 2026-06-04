import requests
import json
import os
import urllib3
import socket

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

GROUP_ID = "4"
TOKEN = os.getenv('GITLAB_TOKEN')

if not TOKEN and os.path.exists('auth.json'):
    try:
        with open('auth.json', 'r') as f:
            auth_data = json.load(f)
            TOKEN = auth_data.get('gitlab-token', {}).get('gitlab.bcame.it')
    except:
        pass

def get_base_url():
    try:
        requests.get("http://gitlab-core", timeout=0.5)
        return "http://gitlab-core"
    except:
        return "https://gitlab.bcame.it"

BASE_URL = get_base_url()
API_URL = f"{BASE_URL}/api/v4/groups/{GROUP_ID}/projects?include_subgroups=true"

def get_repos():
    try:
        r = requests.get(API_URL, headers={"PRIVATE-TOKEN": TOKEN}, timeout=10, verify=False)
        r.raise_for_status()
        projects = r.json()
        
        filtered_repos = []
        for p in projects:
            if p['name'].startswith('modulo-'):
                repo_url = p['http_url_to_repo'].replace("https://gitlab.bcame.it", "http://gitlab-core")
                filtered_repos.append({"type": "vcs", "url": repo_url})
        
        return filtered_repos
    except:
        return []

config = {
    "name": "bcame/satis",
    "homepage": "https://satis.bcame.it",
    "repositories": get_repos(),
    "require-all": True,
    "config": {
        "secure-http": False,
        "gitlab-domains": ["gitlab.bcame.it"]
    },
    "archive": {"directory": "dist", "format": "tar", "skip-dev": True}
}

with open('satis.json', 'w') as f:
    json.dump(config, f, indent=4)