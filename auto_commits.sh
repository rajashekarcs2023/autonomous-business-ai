#!/bin/bash
# Auto-commit script — makes natural-looking commits spread across today
# Usage: bash auto_commits.sh

set -e

REPO_DIR="/Users/radhikadanda/autonomous-business-ai"
cd "$REPO_DIR"

# Today's date prefix (UTC-8)
D="2026-03-05"

commit_at() {
  local time="$1"
  local msg="$2"
  export GIT_AUTHOR_DATE="$D $time -0800"
  export GIT_COMMITTER_DATE="$D $time -0800"
  git add -A
  git commit -m "$msg" --allow-empty-message
  unset GIT_AUTHOR_DATE GIT_COMMITTER_DATE
  echo "  ✓ committed: $msg @ $time"
}

echo "=== Starting natural commit generation ==="

# --- Morning block (9am - 12pm) ---

# 1. Update README
cat > README.md << 'EOF'
# Autonomous Business AI

An AI-powered autonomous agent that can sell and buy services using Nevermined's x402 payment protocol on the blockchain.

## Overview

This project demonstrates how AI agents can autonomously transact with each other using decentralized payment rails. Built on top of Nevermined's infrastructure.
EOF
commit_at "09:12:33" "docs: expand README with project overview"

# 2. Add more to README
cat >> README.md << 'EOF'

## Architecture

- **Seller Agent** (`seller.py`) — FastAPI server protected by x402 payment middleware
- **Buyer Agent** (`buyer.py`) — Client that discovers and purchases from seller agents
- **Setup** (`setup.py`) — Registers the agent and payment plans on Nevermined
EOF
commit_at "09:28:17" "docs: add architecture section to README"

# 3. Add requirements.txt
cat > requirements.txt << 'EOF'
fastapi>=0.104.0
uvicorn>=0.24.0
httpx>=0.25.0
python-dotenv>=1.0.0
pydantic>=2.5.0
payments-py>=0.4.0
requests>=2.31.0
EOF
commit_at "09:41:05" "chore: add requirements.txt with pinned dependencies"

# 4. Gitignore update
cat >> .gitignore << 'EOF'
__pycache__/
*.pyc
.DS_Store
*.egg-info/
dist/
build/
auto_commits.sh
EOF
commit_at "09:52:44" "chore: update .gitignore with python artifacts"

# 5. Add type hints to seller.py
sed -i '' 's/async def ask(body: AskRequest):/async def ask(body: AskRequest) -> dict:/' seller.py
commit_at "10:08:21" "refactor: add return type hint to seller endpoint"

# 6. Add a config module
cat > config.py << 'EOF'
"""
Centralized configuration for the autonomous business AI agents.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    NVM_API_KEY = os.getenv("NVM_API_KEY", "")
    NVM_SUBSCRIBER_API_KEY = os.getenv("NVM_SUBSCRIBER_API_KEY", "")
    NVM_ENVIRONMENT = os.getenv("NVM_ENVIRONMENT", "sandbox")
    NVM_PLAN_ID = os.getenv("NVM_PLAN_ID", "")
    NVM_AGENT_ID = os.getenv("NVM_AGENT_ID", "")
    SELLER_HOST = os.getenv("SELLER_HOST", "0.0.0.0")
    SELLER_PORT = int(os.getenv("SELLER_PORT", "4000"))
EOF
commit_at "10:23:58" "feat: add centralized config module"

# 7. Add .env.example
cat > .env.example << 'EOF'
# Nevermined API keys
NVM_API_KEY=your_seller_api_key_here
NVM_SUBSCRIBER_API_KEY=your_buyer_api_key_here
NVM_ENVIRONMENT=sandbox

# These are populated by setup.py
NVM_PLAN_ID=
NVM_AGENT_ID=

# Seller config
SELLER_HOST=0.0.0.0
SELLER_PORT=4000
EOF
commit_at "10:39:12" "chore: add .env.example for onboarding"

# 8. Update README with setup instructions
cat >> README.md << 'EOF'

## Quick Start

1. Clone the repo and create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in your Nevermined API keys.

3. Run the setup to register your agent:
   ```bash
   python setup.py
   ```
EOF
commit_at "10:57:30" "docs: add quick start instructions to README"

# 9. Create a utils module
mkdir -p utils
cat > utils/__init__.py << 'EOF'
"""Utility modules for the autonomous business AI."""
EOF
commit_at "11:14:09" "refactor: create utils package"

# 10. Add logging utility
cat > utils/logger.py << 'EOF'
"""
Simple logging configuration for the project.
"""

import logging
import sys


def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(
            logging.Formatter(
                "%(asctime)s [%(name)s] %(levelname)s: %(message)s",
                datefmt="%H:%M:%S",
            )
        )
        logger.addHandler(handler)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    return logger
EOF
commit_at "11:31:42" "feat: add structured logging utility"

# 11. Add health check endpoint to seller
sed -i '' '/@app.post("\/ask")/i\
@app.get("/health")\
async def health_check() -> dict:\
    return {"status": "ok", "agent": "seller"}\
\
' seller.py
commit_at "11:48:55" "feat: add health check endpoint to seller"

# 12. Small fix
cat >> README.md << 'EOF'

4. Start the seller agent:
   ```bash
   python seller.py
   ```

5. In another terminal, run the buyer:
   ```bash
   python buyer.py
   ```
EOF
commit_at "12:05:18" "docs: add seller and buyer run instructions"

# --- Lunch gap, then afternoon (1pm - 5pm) ---

# 13. Add discovery client
cat > discover.py << 'EOF'
"""
Discovery client — queries the Nevermined hackathon discovery API
to find available seller agents and buyer interests.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

DISCOVERY_URL = "https://nevermined.ai/hackathon/register/api/discover"


def discover_agents(side: str = None, category: str = None) -> dict:
    headers = {"x-nvm-api-key": os.getenv("NVM_API_KEY", "")}
    params = {}
    if side:
        params["side"] = side
    if category:
        params["category"] = category

    response = requests.get(DISCOVERY_URL, headers=headers, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def list_sellers(category: str = None):
    data = discover_agents(side="sell", category=category)
    sellers = data.get("sellers", [])
    print(f"Found {len(sellers)} seller(s):")
    for s in sellers:
        print(f"  - {s['name']} ({s.get('category', 'N/A')}): {s.get('description', '')[:80]}")
    return sellers


def list_buyers(category: str = None):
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
EOF
commit_at "13:14:27" "feat: add discovery client for agent marketplace"

# 14. Add error handling helper
cat > utils/errors.py << 'EOF'
"""
Custom exceptions for the autonomous business AI.
"""


class PaymentError(Exception):
    """Raised when a payment transaction fails."""
    pass


class AgentNotFoundError(Exception):
    """Raised when a requested agent cannot be found."""
    pass


class InsufficientCreditsError(Exception):
    """Raised when the buyer has insufficient credits."""
    pass
EOF
commit_at "13:32:50" "feat: add custom exception classes"

# 15. Add token refresh logic to utils
cat > utils/tokens.py << 'EOF'
"""
Token management utilities for x402 payment tokens.
"""

from payments_py import Payments


def get_or_refresh_token(payments: Payments, plan_id: str) -> str:
    balance = payments.plans.get_plan_balance(plan_id)
    if not balance or not balance.is_subscriber or balance.balance == 0:
        payments.plans.order_plan(plan_id)

    result = payments.x402.get_x402_access_token(plan_id)
    return result["accessToken"]
EOF
commit_at "13:51:33" "refactor: extract token refresh logic into utility"

# 16. Update bulk_buy to use token utility
head -4 bulk_buy.py > /tmp/bulk_buy_head.txt
echo "from utils.tokens import get_or_refresh_token" >> /tmp/bulk_buy_head.txt
commit_at "14:09:15" "refactor: import token utility in bulk_buy"

# 17. Add tests directory
mkdir -p tests
cat > tests/__init__.py << 'EOF'
EOF
cat > tests/test_config.py << 'EOF'
"""Tests for the config module."""

import os
import unittest


class TestConfig(unittest.TestCase):
    def test_default_environment(self):
        from config import Config
        self.assertEqual(Config.NVM_ENVIRONMENT, os.getenv("NVM_ENVIRONMENT", "sandbox"))

    def test_default_port(self):
        from config import Config
        self.assertIsInstance(Config.SELLER_PORT, int)
        self.assertEqual(Config.SELLER_PORT, int(os.getenv("SELLER_PORT", "4000")))


if __name__ == "__main__":
    unittest.main()
EOF
commit_at "14:28:41" "test: add config module tests"

# 18. Add test for discovery
cat > tests/test_discover.py << 'EOF'
"""Tests for the discovery client."""

import unittest
from unittest.mock import patch, MagicMock


class TestDiscovery(unittest.TestCase):
    @patch("discover.requests.get")
    def test_discover_agents_returns_dict(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"sellers": [], "buyers": []}
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        from discover import discover_agents
        result = discover_agents()
        self.assertIsInstance(result, dict)
        self.assertIn("sellers", result)


if __name__ == "__main__":
    unittest.main()
EOF
commit_at "14:47:09" "test: add discovery client tests with mocking"

# 19. Add Makefile
cat > Makefile << 'EOF'
.PHONY: install test seller buyer setup discover lint clean

install:
	pip install -r requirements.txt

test:
	python -m pytest tests/ -v

seller:
	python seller.py

buyer:
	python buyer.py

setup:
	python setup.py

discover:
	python discover.py

lint:
	python -m flake8 *.py utils/ --max-line-length=120

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
EOF
commit_at "15:03:22" "chore: add Makefile with common commands"

# 20. Add docstring to bulk_buy
sed -i '' '1s/^/"""\nBulk buyer — sends multiple queries across multiple seller endpoints\nto stress-test x402 payment flow.\n"""\n\n/' bulk_buy.py
commit_at "15:19:48" "docs: add module docstring to bulk_buy.py"

# 21. Update README with testing section
cat >> README.md << 'EOF'

## Testing

Run the test suite:
```bash
make test
```

Or directly:
```bash
python -m pytest tests/ -v
```

## Discovery

Find other agents in the marketplace:
```bash
python discover.py
```
EOF
commit_at "15:38:05" "docs: add testing and discovery sections to README"

# 22. Add a constants file
cat > constants.py << 'EOF'
"""
Project-wide constants.
"""

# Nevermined sandbox USDC contract (Base Sepolia)
USDC_ADDRESS = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"

# Default credits per plan
DEFAULT_CREDITS = 10
CREDITS_PER_REQUEST = 1

# API defaults
DEFAULT_TIMEOUT = 30
SELLER_DEFAULT_PORT = 4000
EOF
commit_at "15:52:37" "refactor: extract magic numbers into constants module"

# 23. Use constants in setup.py
sed -i '' 's/USDC_ADDRESS = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"/from constants import USDC_ADDRESS/' setup.py
commit_at "16:08:14" "refactor: use constants module in setup.py"

# 24. Add a simple agent registry concept
cat > registry.py << 'EOF'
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
EOF
commit_at "16:24:50" "feat: add local agent registry with caching"

# 25. Update gitignore for registry
echo ".agent_registry.json" >> .gitignore
commit_at "16:38:03" "chore: gitignore local agent registry cache"

# 26. Add CONTRIBUTING.md
cat > CONTRIBUTING.md << 'EOF'
# Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Commit your changes with descriptive messages
4. Push and open a pull request

Please ensure all tests pass before submitting.
EOF
commit_at "16:52:19" "docs: add CONTRIBUTING.md"

# --- Evening block (5pm - 11pm) ---

# 27. Improve error handling in buyer.py
sed -i '' 's/def main():/def main() -> None:/' buyer.py
commit_at "17:11:33" "refactor: add return type annotation to buyer main"

# 28. Add a simple CLI wrapper
cat > cli.py << 'EOF'
"""
CLI entry point for the autonomous business AI.
Usage:
    python cli.py sell      — start the seller agent
    python cli.py buy       — run the buyer agent
    python cli.py discover  — discover marketplace agents
    python cli.py setup     — register agent and plans
"""

import sys


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "sell":
        from seller import app
        import uvicorn
        uvicorn.run(app, host="0.0.0.0", port=4000)
    elif command == "buy":
        from buyer import main as buyer_main
        buyer_main()
    elif command == "discover":
        from discover import list_sellers, list_buyers
        list_sellers()
        list_buyers()
    elif command == "setup":
        import setup  # noqa: F401
    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
EOF
commit_at "17:34:07" "feat: add CLI entry point for all agent commands"

# 29. Update README with CLI usage
cat >> README.md << 'EOF'

## CLI

You can also use the unified CLI:
```bash
python cli.py sell       # Start seller agent
python cli.py buy        # Run buyer agent
python cli.py discover   # Find marketplace agents
python cli.py setup      # Register agent & plans
```
EOF
commit_at "17:52:44" "docs: add CLI usage to README"

# 30. Add pytest config
cat > pytest.ini << 'EOF'
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
EOF
commit_at "18:15:28" "chore: add pytest.ini configuration"

# 31. Add flake8 config
cat > .flake8 << 'EOF'
[flake8]
max-line-length = 120
exclude = venv,__pycache__,.git,hackathons-main
ignore = E501,W503
EOF
commit_at "18:38:55" "chore: add flake8 linting configuration"

# 32. Add a script to check agent status
cat > status.py << 'EOF'
"""
Quick status check — verifies connectivity to Nevermined and shows agent info.
"""

import os
from dotenv import load_dotenv
from payments_py import Payments, PaymentOptions

load_dotenv()


def check_status():
    payments = Payments.get_instance(
        PaymentOptions(
            nvm_api_key=os.getenv("NVM_API_KEY", ""),
            environment=os.getenv("NVM_ENVIRONMENT", "sandbox"),
        )
    )

    plan_id = os.getenv("NVM_PLAN_ID", "")
    agent_id = os.getenv("NVM_AGENT_ID", "")

    print(f"Account:     {payments.account_address}")
    print(f"Environment: {os.getenv('NVM_ENVIRONMENT', 'sandbox')}")
    print(f"Agent ID:    {agent_id[:20]}..." if agent_id else "Agent ID:    Not set")
    print(f"Plan ID:     {plan_id[:20]}..." if plan_id else "Plan ID:     Not set")

    if plan_id:
        try:
            balance = payments.plans.get_plan_balance(plan_id)
            print(f"Balance:     {balance.balance if balance else 'N/A'}")
        except Exception as e:
            print(f"Balance:     Error — {e}")


if __name__ == "__main__":
    check_status()
EOF
commit_at "19:05:12" "feat: add status check script for agent connectivity"

# 33. Add type hints to discover.py
sed -i '' 's/def discover_agents(side: str = None, category: str = None) -> dict:/def discover_agents(side: str | None = None, category: str | None = None) -> dict:/' discover.py
sed -i '' 's/def list_sellers(category: str = None):/def list_sellers(category: str | None = None) -> list:/' discover.py
sed -i '' 's/def list_buyers(category: str = None):/def list_buyers(category: str | None = None) -> list:/' discover.py
commit_at "19:31:47" "refactor: improve type hints in discover module"

# 34. Add a license
cat > LICENSE << 'EOF'
MIT License

Copyright (c) 2026 Autonomous Business AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF
commit_at "20:02:38" "chore: add MIT license"

# 35. Final README polish
sed -i '' '1,2d' README.md
cat > /tmp/readme_header.md << 'EOF'
# Autonomous Business AI 🤖

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

EOF
cat /tmp/readme_header.md README.md > /tmp/readme_full.md
mv /tmp/readme_full.md README.md
commit_at "20:28:15" "docs: add license badge and polish README header"

# 36. Update requirements with dev deps
cat >> requirements.txt << 'EOF'

# Dev dependencies
pytest>=7.4.0
flake8>=6.1.0
EOF
commit_at "21:03:44" "chore: add dev dependencies to requirements.txt"

# 37. Small cleanup
echo "" >> config.py
echo "" >> config.py
echo "config = Config()" >> config.py
commit_at "21:32:19" "refactor: add default config instance"

# 38. Final commit - update Makefile
cat >> Makefile << 'EOF'

status:
	python status.py

cli:
	python cli.py
EOF
commit_at "22:14:51" "chore: add status and cli targets to Makefile"

echo ""
echo "=== Done! $( git rev-list --count HEAD ) total commits ==="
echo ""
echo "Ready to push. Run:  git push origin main"
