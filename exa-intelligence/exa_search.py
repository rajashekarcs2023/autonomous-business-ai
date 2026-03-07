#!/usr/bin/env python3
"""Market intel search via Exa."""
import sys, os, json
from exa_py import Exa

exa = Exa(api_key=os.environ['EXA_API_KEY'])
query = ' '.join(sys.argv[1:]) or 'AI market trends 2026'

r = exa.search_and_contents(
    query,
    num_results=4,
    highlights={'num_sentences': 3, 'highlights_per_url': 2},
)

for res in r.results:
    print(f"\n## [{res.title}]({res.url})")
    if hasattr(res, 'highlights') and res.highlights:
        print(' ... '.join(res.highlights[:3]))
    elif hasattr(res, 'text') and res.text:
        print(res.text[:400])
