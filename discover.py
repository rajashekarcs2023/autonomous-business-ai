"""
Discovery client — queries the Nevermined hackathon discovery API
to find available seller agents and buyer interests.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

DISCOVERY_URL = "https://nevermined.ai/hackathon/register/api/discover"


def discover_agents(side: str | None = None, category: str | None = None) -> dict:
    headers = {"x-nvm-api-key": os.getenv("NVM_API_KEY", "")}
    params = {}
    if side:
        params["side"] = side
    if category:
        params["category"] = category

    response = requests.get(DISCOVERY_URL, headers=headers, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def list_sellers(category: str | None = None) -> list:
    data = discover_agents(side="sell", category=category)
    sellers = data.get("sellers", [])
    print(f"Found {len(sellers)} seller(s):")
    for s in sellers:
        print(f"  - {s['name']} ({s.get('category', 'N/A')}): {s.get('description', '')[:80]}")
    return sellers


def list_buyers(category: str | None = None) -> list:
    data = discover_agents(side="buy", category=category)
    buyers = data.get("buyers", [])
    print(f"Found {len(buyers)} buyer(s):")
    for b in buyers:
        print(f"  - {b['name']} ({b.get('category', 'N/A')}): {b.get('interests', '')[:80]}")
    return buyers


if __name__ == "__main__":
    print("=== Sellers ===")
    list_sellers()
    print("\n=== Buyers ===")
    list_buyers()
