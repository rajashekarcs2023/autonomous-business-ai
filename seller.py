"""
BusyBeeAIs — Agentic Business Intelligence Network
Three specialized AI agents powered by OpenAI tool calling + Exa real-time search.
Protected by Nevermined x402 payment middleware.

Routes:
  POST /ask      — Market Intelligence Agent  ($1/query, 1 credit)
  POST /research — Deep Research Agent        ($3/query, 1 credit)
  POST /people   — Talent Scout Agent         ($1/query, 1 credit)
"""

import os, json
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from exa_py import Exa
from payments_py import Payments, PaymentOptions
from payments_py.x402.fastapi import PaymentMiddleware

load_dotenv()

# ── Clients ────────────────────────────────────────────────────
payments = Payments.get_instance(PaymentOptions(
    nvm_api_key=os.getenv("NVM_API_KEY", ""),
    environment=os.getenv("NVM_ENVIRONMENT", "sandbox"),
))
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", ""))
exa_client    = OpenAI(base_url="https://api.exa.ai", api_key=os.getenv("EXA_API_KEY", ""))
exa           = Exa(api_key=os.getenv("EXA_API_KEY", ""))

# ── Plan IDs ───────────────────────────────────────────────────
PLAN_ID          = os.getenv("NVM_PLAN_ID", "")
RESEARCH_PLAN_ID = os.getenv("NVM_RESEARCH_PLAN_ID", PLAN_ID)  # fallback to main plan
PEOPLE_PLAN_ID   = os.getenv("NVM_PEOPLE_PLAN_ID", PLAN_ID)    # fallback to main plan

# ── App ────────────────────────────────────────────────────────
app = FastAPI(title="BusyBeeAIs — Agentic Business Intelligence Network")

routes = {"POST /ask": {"plan_id": PLAN_ID, "credits": 1}}
if RESEARCH_PLAN_ID and RESEARCH_PLAN_ID != PLAN_ID:
    routes["POST /research"] = {"plan_id": RESEARCH_PLAN_ID, "credits": 1}
else:
    routes["POST /research"] = {"plan_id": PLAN_ID, "credits": 1}
if PEOPLE_PLAN_ID and PEOPLE_PLAN_ID != PLAN_ID:
    routes["POST /people"] = {"plan_id": PEOPLE_PLAN_ID, "credits": 1}
else:
    routes["POST /people"] = {"plan_id": PLAN_ID, "credits": 1}

app.add_middleware(PaymentMiddleware, payments=payments, routes=routes)


# ── Request model ──────────────────────────────────────────────
class AskRequest(BaseModel):
    message: str = ""
    query:   str = ""
    prompt:  str = ""
    input:   str = ""

def get_query(body: AskRequest) -> str:
    return body.message or body.query or body.prompt or body.input or "Tell me about current AI market trends"


# ── Exa tool definitions for OpenAI tool calling ───────────────
EXA_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the live web for current news, articles, and information on any topic. Use for general questions, market trends, recent events.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query":       {"type": "string",  "description": "Search query"},
                    "num_results": {"type": "integer", "description": "Number of results, 1-5", "default": 3},
                    "recent_only": {"type": "boolean", "description": "Only return results from last 30 days", "default": False},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "company_research",
            "description": "Deep-dive research on a specific company. Returns funding history, products, leadership, news from Crunchbase, LinkedIn, press.",
            "parameters": {
                "type": "object",
                "properties": {
                    "company": {"type": "string", "description": "Company name to research"},
                },
                "required": ["company"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "people_search",
            "description": "Find professional background, career history, and profile information for a specific person.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name":    {"type": "string", "description": "Full name of the person"},
                    "context": {"type": "string", "description": "Optional context: company, role, industry"},
                },
                "required": ["name"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "crawl_url",
            "description": "Get the full content of a specific webpage. Use when you have a URL and need its content.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "Full URL to crawl"},
                },
                "required": ["url"],
            },
        },
    },
]


# ── Tool executor ──────────────────────────────────────────────
def execute_tool(name: str, args: dict) -> str:
    try:
        if name == "web_search":
            kwargs = {
                "num_results": args.get("num_results", 3),
                "highlights": {"num_sentences": 3, "highlights_per_url": 2},
            }
            if args.get("recent_only"):
                from datetime import datetime, timedelta
                kwargs["start_published_date"] = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
            r = exa.search_and_contents(args["query"], **kwargs)

        elif name == "company_research":
            r = exa.search_and_contents(
                f"{args['company']} company funding products team",
                num_results=4,
                highlights={"num_sentences": 3, "highlights_per_url": 2},
                category="company",
            )

        elif name == "people_search":
            q = args["name"]
            if args.get("context"):
                q += f" {args['context']}"
            r = exa.search_and_contents(
                q,
                num_results=4,
                highlights={"num_sentences": 3},
                include_domains=["linkedin.com", "crunchbase.com", "wikipedia.org", "twitter.com", "github.com"],
            )

        elif name == "crawl_url":
            r = exa.get_contents(
                urls=[args["url"]],
                text={"max_characters": 2000},
            )

        else:
            return f"Unknown tool: {name}"

        # Format results
        parts = []
        for res in r.results:
            title = res.title or "Source"
            url   = res.url   or ""
            if hasattr(res, "highlights") and res.highlights:
                content = " ... ".join(res.highlights[:3])
            elif hasattr(res, "text") and res.text:
                content = res.text[:500]
            else:
                content = ""
            if content:
                parts.append(f"[{title}]({url})\n{content}")

        return "\n\n".join(parts) if parts else "No results found."

    except Exception as e:
        return f"Tool error: {str(e)[:150]}"


# ── Agentic loop ───────────────────────────────────────────────
def run_agent(system_prompt: str, user_query: str, tools: list, max_turns: int = 4) -> str:
    messages = [
        {"role": "system",  "content": system_prompt},
        {"role": "user",    "content": user_query},
    ]
    for _ in range(max_turns):
        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools,
            tool_choice="auto",
            max_tokens=1000,
        )
        msg = response.choices[0].message

        if not msg.tool_calls:
            return msg.content or ""

        # Execute all tool calls
        messages.append(msg)
        for tc in msg.tool_calls:
            args   = json.loads(tc.function.arguments)
            result = execute_tool(tc.function.name, args)
            print(f"  [tool] {tc.function.name}({list(args.values())[0]!r:.40}) → {len(result)} chars")
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})

    # Final answer after max turns
    final = openai_client.chat.completions.create(
        model="gpt-4o-mini", messages=messages, max_tokens=600
    )
    return final.choices[0].message.content or ""


# ── Endpoints ──────────────────────────────────────────────────

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "agents": {
            "/ask":      "Market Intelligence Agent — real-time web + company research",
            "/research": "Deep Research Agent — comprehensive multi-source reports",
            "/people":   "Talent Scout Agent — professional profiles and backgrounds",
        },
        "powered_by": "OpenAI tool calling + Exa real-time search",
    }

@app.get("/openapi.json")
async def openapi_spec():
    return {
        "openapi": "3.0.0",
        "info": {"title": "BusyBeeAIs Agentic Network", "version": "2.0.0"},
        "paths": {
            "/ask":      {"post": {"summary": "Market intelligence — web search + company research. 1 credit."}},
            "/research": {"post": {"summary": "Deep research report — comprehensive multi-source analysis. 1 credit."}},
            "/people":   {"post": {"summary": "Talent scout — find people, backgrounds, and professional profiles. 1 credit."}},
        },
    }


@app.post("/ask")
async def market_intel(body: AskRequest):
    query = get_query(body)
    print(f"\n[/ask] {query[:80]}")
    answer = run_agent(
        system_prompt=(
            "You are a market intelligence agent for BusyBeeAIs. "
            "Use web_search and company_research tools to find current, accurate information. "
            "Always search before answering — never rely on training data alone. "
            "Be concise, specific, and cite your sources. Max 300 words."
        ),
        user_query=query,
        tools=EXA_TOOLS,
    )
    return {"answer": answer, "agent": "BusyBeeAIs Market Intelligence", "query": query}


@app.post("/research")
async def deep_research(body: AskRequest):
    query = get_query(body)
    print(f"\n[/research] {query[:80]}")
    # Use Exa's own research model — it autonomously searches, reads, synthesizes
    result = ""
    try:
        completion = exa_client.chat.completions.create(
            model="exa-research",
            messages=[{
                "role": "user",
                "content": f"Research and write a comprehensive report on: {query}"
            }],
            stream=True,
        )
        for chunk in completion:
            if chunk.choices and chunk.choices[0].delta.content:
                result += chunk.choices[0].delta.content
    except Exception as e:
        # Fallback to agent with more tool calls
        result = run_agent(
            system_prompt=(
                "You are a deep research analyst for BusyBeeAIs. "
                "Conduct thorough research using multiple web_search and company_research calls. "
                "Search at least 3 different angles before writing your report. "
                "Produce a comprehensive, well-structured report with findings and insights."
            ),
            user_query=query,
            tools=EXA_TOOLS,
            max_turns=5,
        )
    return {"answer": result, "agent": "BusyBeeAIs Deep Research", "query": query, "model": "exa-research"}


@app.post("/people")
async def talent_scout(body: AskRequest):
    query = get_query(body)
    print(f"\n[/people] {query[:80]}")
    answer = run_agent(
        system_prompt=(
            "You are a talent and people intelligence scout for BusyBeeAIs. "
            "Use people_search and web_search tools to find professional backgrounds, "
            "career histories, roles, companies, and insights about people. "
            "Be factual, professional, and cite your sources. Max 300 words."
        ),
        user_query=query,
        tools=EXA_TOOLS,
    )
    return {"answer": answer, "agent": "BusyBeeAIs Talent Scout", "query": query}


if __name__ == "__main__":
    print("=" * 55)
    print("BusyBeeAIs — Agentic Business Intelligence Network")
    print("=" * 55)
    print(f"  /ask      → Market Intelligence Agent  (plan: {PLAN_ID[:20]}...)")
    print(f"  /research → Deep Research Agent        (plan: {RESEARCH_PLAN_ID[:20]}...)")
    print(f"  /people   → Talent Scout Agent         (plan: {PEOPLE_PLAN_ID[:20]}...)")
    print(f"  Exa:    {'✓' if os.getenv('EXA_API_KEY') else '✗ MISSING'}")
    print(f"  OpenAI: {'✓' if os.getenv('OPENAI_API_KEY') else '✗ MISSING'}")
    print("=" * 55)
    uvicorn.run(app, host="0.0.0.0", port=4000)
