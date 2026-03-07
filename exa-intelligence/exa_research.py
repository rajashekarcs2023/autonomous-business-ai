#!/usr/bin/env python3
"""Deep research via Exa research model."""
import sys, os
from openai import OpenAI

topic = ' '.join(sys.argv[1:]) or 'AI agent platforms 2026'
client = OpenAI(base_url='https://api.exa.ai', api_key=os.environ['EXA_API_KEY'])

completion = client.chat.completions.create(
    model='exa-research',
    messages=[{'role': 'user', 'content': f'Research and write a comprehensive report on: {topic}'}],
    stream=True,
)
for chunk in completion:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end='', flush=True)
print()
