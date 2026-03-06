# Autonomous Business AI

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)


An AI-powered autonomous agent that can sell and buy services using Nevermined's x402 payment protocol on the blockchain.

## Overview

This project demonstrates how AI agents can autonomously transact with each other using decentralized payment rails. Built on top of Nevermined's infrastructure.

## Architecture

- **Seller Agent** (`seller.py`) — FastAPI server protected by x402 payment middleware
- **Buyer Agent** (`buyer.py`) — Client that discovers and purchases from seller agents
- **Setup** (`setup.py`) — Registers the agent and payment plans on Nevermined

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

4. Start the seller agent:
   ```bash
   python seller.py
   ```

5. In another terminal, run the buyer:
   ```bash
   python buyer.py
   ```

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

## CLI

You can also use the unified CLI:
```bash
python cli.py sell       # Start seller agent
python cli.py buy        # Run buyer agent
python cli.py discover   # Find marketplace agents
python cli.py setup      # Register agent & plans
```
