"""
Local agent registry — caches discovered agents for quick lookups.
"""

import json
import os
from datetime import datetime

REGISTRY_FILE = ".agent_registry.json"


def save_registry(agents: dict) -> None:
    agents["_updated"] = datetime.utcnow().isoformat()
    with open(REGISTRY_FILE, "w") as f:
        json.dump(agents, f, indent=2)


def load_registry() -> dict:
    if not os.path.exists(REGISTRY_FILE):
        return {}
    with open(REGISTRY_FILE, "r") as f:
        return json.load(f)


def get_agent_by_name(name: str) -> dict | None:
    registry = load_registry()
    for agent in registry.get("sellers", []):
        if agent.get("name", "").lower() == name.lower():
            return agent
    return None
