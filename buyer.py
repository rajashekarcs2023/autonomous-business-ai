"""
Buyer Agent — discovers seller, purchases plan, and calls protected endpoint.
Run: python buyer.py
"""

import os
import httpx
from dotenv import load_dotenv
from payments_py import Payments, PaymentOptions

load_dotenv()

payments = Payments.get_instance(
    PaymentOptions(
        nvm_api_key=os.getenv("NVM_SUBSCRIBER_API_KEY", ""),
        environment=os.getenv("NVM_ENVIRONMENT", "sandbox"),
    )
)

SELLER_URL = "http://localhost:4000"
PLAN_ID = os.getenv("NVM_PLAN_ID", "")


def main() -> None:
    with httpx.Client(timeout=30.0) as client:
        # Step 1: Hit endpoint without token → expect 402
        res = client.post(f"{SELLER_URL}/ask", json={"query": "What is AI?"})
        print(f"Step 1 (no token): {res.status_code}")  # expects 402

        # Step 2: Check balance, order plan if needed
        balance = payments.plans.get_plan_balance(PLAN_ID)
        print(f"Step 2 (balance): {balance}")
        if not balance or balance.balance == 0:
            print("No credits — ordering plan...")
            order = payments.plans.order_plan(PLAN_ID)
            print(f"Plan ordered: {order}")

        # Step 3: Get x402 access token
        token_result = payments.x402.get_x402_access_token(PLAN_ID)
        access_token = token_result["accessToken"]
        print(f"Step 3 (token): obtained ({len(access_token)} chars)")

        # Step 4: Call seller with token → expect 200
        res2 = client.post(
            f"{SELLER_URL}/ask",
            headers={"payment-signature": access_token},
            json={"query": "What is AI?"},
        )
        if res2.status_code == 200:
            print(f"Step 4 (paid call): {res2.status_code}", res2.json())
        else:
            print(f"Step 4 (paid call): {res2.status_code}", res2.text)


if __name__ == "__main__":
    main()
