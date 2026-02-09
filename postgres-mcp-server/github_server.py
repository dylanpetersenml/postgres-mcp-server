from typing import List, Dict, Optional
import os
import requests
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("github-server")

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
if not GITHUB_TOKEN:
    raise RuntimeError("Missing GITHUB_TOKEN in environment/.env")

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}

def _get(url: str, headers: dict, params: Optional[dict] = None) -> dict:
    r = requests.get(url, headers=headers, params=params, timeout=20)
    r.raise_for_status()
    return r.json()

@mcp.tool()
async def github_list_repo_files(owner: str, repo: str, path: str = "", ref: str = "main"):
    url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
    data = _get(url, headers=HEADERS, params={"ref": ref})

    if isinstance(data, dict):
        return [{"type": data.get("type"), "path": data.get("path"), "name": data.get("name")}]

    return [{"type": x.get("type"), "path": x.get("path"), "name": x.get("name")} for x in data]

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
