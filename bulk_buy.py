"""
Bulk buyer — sends multiple queries across multiple seller endpoints
to stress-test x402 payment flow.
"""

import os, requests
from dotenv import load_dotenv
from payments_py import Payments, PaymentOptions

load_dotenv()

FREE_PLAN_ID = '62132339823439076950399695238634927378738244877172775303591114485168828025410'

payments = Payments.get_instance(PaymentOptions(
    nvm_api_key=os.getenv('NVM_API_KEY', ''),
    environment='sandbox',
))

endpoints = [
    ('Market Intel Agent',     'https://us14.abilityai.dev/api/paid/market-intel/chat'),
    ('QA Checker Agent',       'https://us14.abilityai.dev/api/paid/qa-checker/chat'),
    ('Nexus Intelligence Hub', 'https://us14.abilityai.dev/api/paid/nexus/chat'),
]

queries = [
    'What is AI?',
    'Analyze the crypto market trend',
    'What are the top DeFi protocols?',
    'Give me a market sizing for AI agents',
    'Who are the main competitors in the LLM space?',
    'What is the TAM for autonomous agents?',
    'Summarize the current state of Web3',
    'What is Nevermined?',
    'Explain payment rails for AI agents',
    'What are the best practices for agent monetization?',
]

def get_fresh_token():
    balance = payments.plans.get_plan_balance(FREE_PLAN_ID)
    if not balance or not balance.is_subscriber or balance.balance == 0:
        print('[Re-ordering free plan...]')
        payments.plans.order_plan(FREE_PLAN_ID)
    token = payments.x402.get_x402_access_token(FREE_PLAN_ID)['accessToken']
    print('[Token obtained]')
    return token

total = 0
success = 0
token = get_fresh_token()

for query in queries:
    for name, url in endpoints:
        if total > 0 and total % 9 == 0:
            token = get_fresh_token()
        try:
            r = requests.post(url, headers={'payment-signature': token}, json={'message': query}, timeout=60)
            status = r.status_code
            if status == 403:
                token = get_fresh_token()
                r = requests.post(url, headers={'payment-signature': token}, json={'message': query}, timeout=60)
                status = r.status_code
            snippet = r.text[:80].replace('\n', ' ')
        except Exception as e:
            status = 'TIMEOUT'
            snippet = str(e)[:60]
        total += 1
        if status == 200:
            success += 1
        print(f'[{total:02d}] {name[:22]} | {status} | {snippet}')

print(f'\nDone! {success}/{total} successful transactions')
