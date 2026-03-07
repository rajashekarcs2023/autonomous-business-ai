"""Quick test of all 3 agents through real payment flow."""
import os, requests
from dotenv import load_dotenv
load_dotenv()
from payments_py import Payments, PaymentOptions

API_KEY = os.getenv('NVM_API_KEY')
PLAN_ID = os.getenv('NVM_PLAN_ID')
payments = Payments.get_instance(PaymentOptions(nvm_api_key=API_KEY, environment='sandbox'))

def token():
    return payments.x402.get_x402_access_token(PLAN_ID)['accessToken']

def ask(route, query):
    t = token()
    r = requests.post(f'http://localhost:4000{route}',
        headers={'payment-signature': t, 'Content-Type': 'application/json'},
        json={'message': query}, timeout=60)
    if r.status_code == 200:
        d = r.json()
        print(f"  Agent: {d.get('agent')}")
        print(f"  Answer ({len(d.get('answer',''))} chars):")
        print(f"  {d['answer'][:350]}")
    else:
        print(f"  ERROR {r.status_code}: {r.text[:100]}")

print("="*60)
print("TEST 1: /ask — Market Intelligence (tool calling)")
print("="*60)
ask('/ask', 'What are the top AI agent platforms competing with Nevermined in 2026?')

print("\n" + "="*60)
print("TEST 2: /research — Deep Research (exa-research model)")
print("="*60)
ask('/research', 'What is the current state of agent-to-agent payment protocols in 2026?')

print("\n" + "="*60)
print("TEST 3: /people — Talent Scout (people search)")
print("="*60)
ask('/people', 'Find background on Dani Osorio, CEO of Nevermined')
