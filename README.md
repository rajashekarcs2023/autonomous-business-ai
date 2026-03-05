# Autonomous Business AI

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
