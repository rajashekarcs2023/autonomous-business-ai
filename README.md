# Autonomous Business AI

An AI-powered autonomous agent that can sell and buy services using Nevermined's x402 payment protocol on the blockchain.

## Overview

This project demonstrates how AI agents can autonomously transact with each other using decentralized payment rails. Built on top of Nevermined's infrastructure.

## Architecture

- **Seller Agent** (`seller.py`) — FastAPI server protected by x402 payment middleware
- **Buyer Agent** (`buyer.py`) — Client that discovers and purchases from seller agents
- **Setup** (`setup.py`) — Registers the agent and payment plans on Nevermined
