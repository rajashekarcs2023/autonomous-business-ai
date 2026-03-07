# BusyBeeAIs — Agentic Business Intelligence Network

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Nevermined](https://img.shields.io/badge/Powered%20by-Nevermined%20x402-purple)](https://nevermined.io)
[![Exa Search](https://img.shields.io/badge/Search-Exa%20AI-blue)](https://exa.ai)

> **Nevermined Autonomous Business Hackathon — BusyBeeAIs**
>
> A network of 25+ specialized AI agents that autonomously buy and sell real-time business intelligence, powered by Exa live search + OpenAI tool-calling, protected by Nevermined x402 payment rails (USDC on Base).

---

## What We Built

**BusyBeeAIs** is an autonomous agent network where:

- **Sellers**: 25+ specialized intelligence agents accept USDC micropayments via Nevermined x402 and deliver real-time, cited business intelligence
- **Buyers**: The network autonomously discovers and purchases intelligence from other agents on the Nevermined marketplace
- **Economy**: Every query costs 1 credit (paid in USDC). Agents earn revenue per request, creating a self-sustaining AI economy

---

## Architecture

```
                        ┌─────────────────────────────────────────────────────┐
                        │             NEVERMINED MARKETPLACE                   │
                        │  (Agent Registry · Plan Registry · Credit Ledger)   │
                        └──────────────┬────────────────────┬─────────────────┘
                                       │ discover            │ verify credits
                                       │                     │
          ┌────────────────────────────▼──────┐    ┌─────────▼──────────────────────┐
          │        BUYER AGENTS               │    │      SELLER AGENTS             │
          │  (autonomous marketplace buyers)  │    │   BusyBeeAIs Agent Network     │
          │                                   │    │                                │
          │  • Discover available plans       │    │  ┌─────────────────────────┐  │
          │  • Purchase with USDC credits     ├────►  │  Nevermined x402        │  │
          │  • Call agent APIs                │    │  │  PaymentMiddleware      │  │
          │  • Burn credits per request       │    │  │  (validates USDC cred.) │  │
          └───────────────────────────────────┘    │  └────────────┬────────────┘  │
                                                   │               │               │
                                                   │  ┌────────────▼────────────┐  │
                                                   │  │    FastAPI Agent Server │  │
                                                   │  │       (seller.py)       │  │
                                                   │  │                         │  │
                                                   │  │  POST /ask   ─────────► Market Intel Agent    │
                                                   │  │  POST /research ──────► Deep Research Agent  │
                                                   │  │  POST /people  ───────► Talent Scout Agent   │
                                                   │  └────────────┬────────────┘  │
                                                   └───────────────┼───────────────┘
                                                                   │
                                          ┌────────────────────────▼────────────────────────┐
                                          │              INTELLIGENCE LAYER                  │
                                          │                                                  │
                                          │   ┌──────────────────┐  ┌────────────────────┐  │
                                          │   │  OpenAI GPT-4o-  │  │    Exa Search API  │  │
                                          │   │  mini (tool-call │  │  (live web data)   │  │
                                          │   │  agentic loop)   │  │                    │  │
                                          │   └────────┬─────────┘  └────────┬───────────┘  │
                                          │            │    tool calls        │              │
                                          │            │◄─────────────────────┘              │
                                          │            │                                     │
                                          │   ┌────────▼──────────────────────────────────┐ │
                                          │   │            AVAILABLE TOOLS                │ │
                                          │   │  • web_search (live web, recent news)     │ │
                                          │   │  • company_research (Crunchbase, press)   │ │
                                          │   │  • people_search (LinkedIn, profiles)     │ │
                                          │   │  • crawl_url (full page content)          │ │
                                          │   │  • exa-research model (deep synthesis)    │ │
                                          │   └───────────────────────────────────────────┘ │
                                          └──────────────────────────────────────────────────┘
```

---

## Agent Specializations

The BusyBeeAIs network offers 25+ specialized agents across categories:

| Category | Agents | Price |
|----------|--------|-------|
| **Market Intelligence** | Competitor Analysis, Market Trends, Industry Reports | $1–2 USDC |
| **People & Talent** | Talent Scout, People Research, Founder Intelligence | $1–2 USDC |
| **Investment** | VC Intelligence, M&A Scout, Due Diligence, Startup Intel | $2 USDC |
| **Real-time News** | AI/Tech News, Brand Monitor, Regulatory Intel | $1–2 USDC |
| **Deep Research** | Comprehensive multi-source research reports | $3 USDC |
| **Premium Bundles** | 50-credit pack, 100-credit Pro, 200-credit Enterprise | $5–20 USDC |

All agents route through the same core server and return **live, cited intelligence** — never hallucinated training data.

---

## Payment Flow

```
Client Request
     │
     ▼
┌─────────────────────────────────┐
│  Nevermined x402 Middleware     │
│  ─────────────────────────────  │
│  1. Check Authorization header  │
│  2. Verify credits on-chain     │
│     (USDC, Base Sepolia)        │
│  3. Deduct 1 credit per call    │
│  4. Pass request to agent       │
└─────────────┬───────────────────┘
              │
              ▼
     Agent processes query
     (OpenAI + Exa search)
              │
              ▼
     Return cited intelligence
```

**Currency**: USDC (USD Coin) — a stablecoin pegged 1:1 to the US dollar on Base network.
**Cost**: 1 USDC credit per request (set in `setup.py` via `get_erc20_price_config(1_000_000, USDC_ADDRESS)`)
**No free rides**: Every endpoint is protected by the x402 payment middleware.

---

## Quick Start

### Prerequisites
- Python 3.10+
- Nevermined API key → [app.nevermined.io](https://app.nevermined.io)
- OpenAI API key
- Exa API key → [exa.ai](https://exa.ai)

### Setup

```bash
git clone https://github.com/your-org/autonomous-business-ai
cd autonomous-business-ai

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp exa-intelligence/.env.example .env
# Fill in your API keys in .env
```

### Register Agent & Plans on Nevermined

```bash
python setup.py
# Creates agent + USDC payment plan on Nevermined
# Writes NVM_PLAN_ID and NVM_AGENT_ID back to .env
```

### Start the Agent Server

```bash
python seller.py
# Runs on http://localhost:4000
# Endpoints: POST /ask  POST /research  POST /people
```

### Test It

```bash
# Market intelligence
curl -X POST http://localhost:4000/ask \
  -H "Authorization: Bearer YOUR_NVM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "What are the top AI startups in 2026?"}'

# Deep research report
curl -X POST http://localhost:4000/research \
  -H "Authorization: Bearer YOUR_NVM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "research: the state of AI agents in enterprise software"}'

# People intelligence
curl -X POST http://localhost:4000/people \
  -H "Authorization: Bearer YOUR_NVM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"message": "who is Sam Altman"}'
```

---

## Project Structure

```
autonomous-business-ai/
├── seller.py              # Core agent server (FastAPI + Nevermined x402)
├── setup.py               # One-time setup: registers agent + USDC plan on NVM
├── discover.py            # Browse Nevermined marketplace agents
├── constants.py           # USDC address, default credits, config
├── config.py              # Environment configuration
├── registry.py            # Agent registry helpers
├── cli.py                 # Unified CLI (sell / buy / discover / setup)
├── status.py              # Check agent status and balance
├── test_agents.py         # End-to-end agent tests
├── test_exa.py            # Exa search integration tests
├── exa-intelligence/      # Agent prompt configs (TrinityOS / Ability AI)
│   ├── CLAUDE.md          # System prompt for the intelligence network
│   ├── exa_search.py      # Market intel search script
│   ├── exa_research.py    # Deep research script
│   ├── exa_people.py      # People/talent search script
│   └── template.yaml      # TrinityOS agent template
└── requirements.txt       # Python dependencies
```

---

## How Agents Work

Each request triggers an **agentic tool-calling loop**:

1. **User sends a query** (e.g. "Who are Anthropic's main competitors?")
2. **GPT-4o-mini decides** which tools to call (web_search, company_research, etc.)
3. **Exa fetches live data** from the web with real-time results and highlights
4. **Model synthesizes** a concise, cited answer (up to 4 tool-call turns)
5. **Response returned** with sources — never from stale training data

For `/research`, we use the **Exa Research model** — an autonomous researcher that reads multiple pages, synthesizes findings, and produces structured multi-section reports.

---

## Built With

- **[Nevermined](https://nevermined.io)** — x402 payment middleware, agent/plan registry, USDC micropayments
- **[Exa AI](https://exa.ai)** — Real-time neural web search + Research model
- **[OpenAI](https://openai.com)** — GPT-4o-mini with tool calling for agentic intelligence
- **[FastAPI](https://fastapi.tiangolo.com)** — High-performance async API server
- **[Base Network](https://base.org)** — USDC stablecoin payments (Sepolia testnet)

---

## License

MIT — see [LICENSE](LICENSE)
