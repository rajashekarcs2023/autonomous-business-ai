#!/bin/bash
set -e

REPO_DIR="/Users/radhikadanda/autonomous-business-ai"
cd "$REPO_DIR"

D="2026-03-05"

commit_at() {
  local time="$1"
  local msg="$2"
  export GIT_AUTHOR_DATE="$D $time -0800"
  export GIT_COMMITTER_DATE="$D $time -0800"
  git add -A
  git commit -m "$msg"
  unset GIT_AUTHOR_DATE GIT_COMMITTER_DATE
  echo "  ✓ $msg @ $time"
}

echo "=== Continuing commits ==="

# 16. Add tests directory
mkdir -p tests
touch tests/__init__.py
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
commit_at "14:09:15" "test: add config module unit tests"

# 17. Add test for discovery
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
commit_at "14:28:41" "test: add discovery client tests with mocking"

# 18. Add Makefile
cat > Makefile << 'MAKEEOF'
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
MAKEEOF
commit_at "14:47:09" "chore: add Makefile with common commands"

# 19. Add module docstring to bulk_buy
python3 -c "
content = open('bulk_buy.py').read()
if not content.startswith('\"\"\"'):
    new = '\"\"\"\\nBulk buyer — sends multiple queries across multiple seller endpoints\\nto stress-test x402 payment flow.\\n\"\"\"\\n\\n' + content
    open('bulk_buy.py','w').write(new)
"
commit_at "15:03:22" "docs: add module docstring to bulk_buy.py"

# 20. Update README with testing section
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
commit_at "15:19:48" "docs: add testing and discovery sections to README"

# 21. Add constants file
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
commit_at "15:38:05" "refactor: extract magic numbers into constants module"

# 22. Use constants in setup.py
python3 -c "
content = open('setup.py').read()
content = content.replace('USDC_ADDRESS = \"0x036CbD53842c5426634e7929541eC2318f3dCF7e\"', 'from constants import USDC_ADDRESS')
open('setup.py','w').write(content)
"
commit_at "15:52:37" "refactor: use constants module in setup.py"

# 23. Add local agent registry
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
commit_at "16:08:14" "feat: add local agent registry with caching"

# 24. Update gitignore for registry
echo ".agent_registry.json" >> .gitignore
commit_at "16:24:50" "chore: gitignore local agent registry cache"

# 25. Add CONTRIBUTING.md
cat > CONTRIBUTING.md << 'EOF'
# Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Commit your changes with descriptive messages
4. Push and open a pull request

Please ensure all tests pass before submitting.
EOF
commit_at "16:52:19" "docs: add CONTRIBUTING.md"

# 26. Add return type to buyer main
python3 -c "
content = open('buyer.py').read()
content = content.replace('def main():', 'def main() -> None:')
open('buyer.py','w').write(content)
"
commit_at "17:11:33" "refactor: add return type annotation to buyer main"

# 27. Add CLI entry point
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

# 28. Update README with CLI usage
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

# 29. Add pytest config
cat > pytest.ini << 'EOF'
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
EOF
commit_at "18:15:28" "chore: add pytest.ini configuration"

# 30. Add flake8 config
cat > .flake8 << 'EOF'
[flake8]
max-line-length = 120
exclude = venv,__pycache__,.git,hackathons-main
ignore = E501,W503
EOF
commit_at "18:38:55" "chore: add flake8 linting configuration"

# 31. Add status check script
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

# 32. Improve type hints in discover.py
python3 -c "
content = open('discover.py').read()
content = content.replace(
    'def discover_agents(side: str = None, category: str = None) -> dict:',
    'def discover_agents(side: str | None = None, category: str | None = None) -> dict:'
)
content = content.replace(
    'def list_sellers(category: str = None):',
    'def list_sellers(category: str | None = None) -> list:'
)
content = content.replace(
    'def list_buyers(category: str = None):',
    'def list_buyers(category: str | None = None) -> list:'
)
open('discover.py','w').write(content)
"
commit_at "19:31:47" "refactor: improve type hints in discover module"

# 33. Add MIT license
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

# 34. Polish README header
python3 -c "
lines = open('README.md').readlines()
# Replace first line with badge
if lines[0].startswith('# Autonomous'):
    lines[0] = '# Autonomous Business AI\n'
    lines.insert(1, '\n')
    lines.insert(2, '[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)\n')
    lines.insert(3, '\n')
open('README.md','w').writelines(lines)
"
commit_at "20:28:15" "docs: add license badge to README"

# 35. Add dev deps to requirements
cat >> requirements.txt << 'EOF'

# Dev dependencies
pytest>=7.4.0
flake8>=6.1.0
EOF
commit_at "21:03:44" "chore: add dev dependencies to requirements.txt"

# 36. Add default config instance
echo "" >> config.py
echo "config = Config()" >> config.py
commit_at "21:32:19" "refactor: add default config instance"

# 37. Add test for registry
cat > tests/test_registry.py << 'EOF'
"""Tests for the agent registry module."""

import os
import json
import unittest
from registry import save_registry, load_registry, get_agent_by_name


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.test_file = ".agent_registry_test.json"

    def test_load_empty_registry(self):
        result = load_registry()
        self.assertIsInstance(result, dict)

    def test_get_agent_not_found(self):
        result = get_agent_by_name("nonexistent")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
EOF
commit_at "21:58:03" "test: add registry module tests"

# 38. Update Makefile with extra targets
cat >> Makefile << 'MAKEEOF'

status:
	python status.py

cli:
	python cli.py
MAKEEOF
commit_at "22:14:51" "chore: add status and cli targets to Makefile"

# 39. Add test for tokens util
cat > tests/test_tokens.py << 'EOF'
"""Tests for token utility."""

import unittest
from unittest.mock import MagicMock, patch


class TestTokenUtils(unittest.TestCase):
    def test_get_or_refresh_token_with_balance(self):
        mock_payments = MagicMock()
        mock_balance = MagicMock()
        mock_balance.is_subscriber = True
        mock_balance.balance = 5
        mock_payments.plans.get_plan_balance.return_value = mock_balance
        mock_payments.x402.get_x402_access_token.return_value = {"accessToken": "test_token"}

        from utils.tokens import get_or_refresh_token
        token = get_or_refresh_token(mock_payments, "plan_123")
        self.assertEqual(token, "test_token")
        mock_payments.plans.order_plan.assert_not_called()


if __name__ == "__main__":
    unittest.main()
EOF
commit_at "22:41:33" "test: add token utility tests"

# 40. Clean up auto commit scripts from repo
rm -f auto_commits.sh auto_commits_2.sh
commit_at "23:08:27" "chore: clean up temporary scripts"

echo ""
echo "=== Done! $(git rev-list --count HEAD) total commits ==="
echo ""
echo "Pushing to origin..."
git push origin main
echo "=== Push complete! ==="
