"""
Bulk buyer — burns through free plan credits across Full Stack Agents
"""
import os, requests
from dotenv import load_dotenv
load_dotenv()
from payments_py import Payments, PaymentOptions

FREE_PLAN_ID = '62132339823439076950399695238634927378738244877172775303591114485168828025410'

payments = Payments.get_instance(PaymentOptions(
    nvm_api_key=os.getenv('NVM_API_KEY', ''),
    environment='sandbox',
))

endpoints = [
    ('QA Checker Agent',       'https://us14.abilityai.dev/api/paid/qa-checker/chat'),
    ('Nexus Intelligence Hub', 'https://us14.abilityai.dev/api/paid/nexus/chat'),
]

queries = [
    'What is machine learning?',
    'Explain blockchain technology',
    'What are smart contracts?',
    'How does tokenization work?',
    'What is decentralized finance?',
]

def get_fresh_token():
    balance = payments.plans.get_plan_balance(FREE_PLAN_ID)
    print(f'  [Balance: {balance.balance} credits]')
    if not balance.is_subscriber or balance.balance == 0:
        print('  [Re-ordering free plan...]')
        payments.plans.order_plan(FREE_PLAN_ID)
    return payments.x402.get_x402_access_token(FREE_PLAN_ID)['accessToken']

total = 0
success = 0
token = get_fresh_token()

for query in queries:
    for name, url in endpoints:
        if total > 0 and total % 8 == 0:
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
            snippet = str(e)[:50]
        total += 1
        if status == 200:
            success += 1
        print(f'[{total:02d}] {name[:22]} | {status} | {snippet}')
        if total >= 10:
            break
    if total >= 10:
        break

print(f'\nDone! {success}/{total} successful')
