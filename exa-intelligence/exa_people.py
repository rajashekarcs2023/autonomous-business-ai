#!/usr/bin/env python3
"""People/talent search via Exa."""
import sys, os
from exa_py import Exa

exa = Exa(api_key=os.environ['EXA_API_KEY'])
args = sys.argv[1:]
query = ' '.join(args)

r = exa.search_and_contents(
    query,
    num_results=4,
    highlights={'num_sentences': 3},
    include_domains=['linkedin.com', 'crunchbase.com', 'wikipedia.org', 'twitter.com', 'github.com'],
)

for res in r.results:
    print(f"\n## [{res.title}]({res.url})")
    if hasattr(res, 'highlights') and res.highlights:
        print(' ... '.join(res.highlights[:3]))
    elif hasattr(res, 'text') and res.text:
        print(res.text[:400])
