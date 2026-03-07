"""Test all Exa endpoints and verify quality of results."""
import os
from dotenv import load_dotenv
load_dotenv()
from exa_py import Exa

exa = Exa(api_key=os.getenv("EXA_API_KEY", ""))

print("="*60)
print("TEST 1: web search + contents")
print("="*60)
r = exa.search_and_contents(
    "AI agent economy autonomous businesses 2026",
    num_results=3,
    text={"max_characters": 500},
)
for res in r.results:
    print(f"\nTitle: {res.title}")
    print(f"URL: {res.url}")
    print(f"Text: {res.text[:200] if res.text else 'N/A'}...")

print("\n" + "="*60)
print("TEST 2: company research")
print("="*60)
r2 = exa.search_and_contents(
    "Nevermined protocol company overview",
    num_results=3,
    text={"max_characters": 500},
    category="company",
)
for res in r2.results:
    print(f"\nTitle: {res.title}")
    print(f"URL: {res.url}")
    print(f"Text: {res.text[:200] if res.text else 'N/A'}...")

print("\n" + "="*60)
print("TEST 3: news search (recent only)")
print("="*60)
from datetime import datetime, timedelta
week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
r3 = exa.search_and_contents(
    "AI startup funding news 2026",
    num_results=3,
    text={"max_characters": 400},
    start_published_date=week_ago,
)
for res in r3.results:
    print(f"\nTitle: {res.title}")
    print(f"URL: {res.url}")
    print(f"Published: {getattr(res, 'published_date', 'N/A')}")
    print(f"Text: {res.text[:150] if res.text else 'N/A'}...")

print("\n" + "="*60)
print("TEST 4: highlights (key sentences)")
print("="*60)
r4 = exa.search_and_contents(
    "x402 payment protocol HTTP payments",
    num_results=3,
    highlights={"num_sentences": 2, "highlights_per_url": 2},
)
for res in r4.results:
    print(f"\nTitle: {res.title}")
    if hasattr(res, 'highlights') and res.highlights:
        for h in res.highlights:
            print(f"  → {h}")

print("\n" + "="*60)
print("TEST 5: full seller flow with different queries")
print("="*60)
import requests

queries = [
    "What is the market cap of Anthropic in 2026?",
    "Best autonomous AI agent platforms for businesses",
    "How is x402 protocol changing API payments?",
]

for q in queries:
    research = exa.search_and_contents(q, num_results=3, text={"max_characters": 400})
    total_text = sum(len(r.text or '') for r in research.results)
    print(f"\nQ: {q[:60]}")
    print(f"  Got {len(research.results)} results, {total_text} chars total")
    print(f"  Top source: {research.results[0].title if research.results else 'none'}")
    print(f"  ✓ Good" if total_text > 200 else "  ✗ Low quality")
