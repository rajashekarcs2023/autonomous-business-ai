"""Test seller quality across different query types."""
import os, requests
from dotenv import load_dotenv
load_dotenv()
from payments_py import Payments, PaymentOptions

API_KEY = os.getenv('NVM_API_KEY')
PLAN_ID = os.getenv('NVM_PLAN_ID')
payments = Payments.get_instance(PaymentOptions(nvm_api_key=API_KEY, environment='sandbox'))

def get_token():
    return payments.x402.get_x402_access_token(PLAN_ID)['accessToken']

def ask(query, token):
    r = requests.post('http://localhost:4000/ask',
        headers={'payment-signature': token, 'Content-Type': 'application/json'},
        json={'message': query}, timeout=40)
    return r.status_code, r.json() if r.status_code == 200 else r.text

queries = [
    ("Company research",  "What is Anthropic's latest valuation and funding in 2026?"),
    ("Market news",       "What are the latest AI startup funding announcements this month?"),
    ("Business analysis", "What are the best AI agent platforms for autonomous businesses?"),
    ("Protocol query",    "How does x402 payment protocol work for AI agents?"),
    ("Personal advice",   "Should I invest in AI infrastructure companies in 2026?"),
]

print("Testing BusyBeeAIs seller quality...\n")
for label, q in queries:
    token = get_token()
    status, result = ask(q, token)
    print(f"[{label}]")
    print(f"Q: {q}")
    if status == 200:
        answer = result.get('answer', '')
        print(f"Status: 200 OK ({len(answer)} chars)")
        print(f"Answer preview: {answer[:250]}")
        print(f"Quality: {'✓ Good' if len(answer) > 100 else '✗ Too short'}")
    else:
        print(f"Status: {status} | {str(result)[:100]}")
    print("-"*60)
