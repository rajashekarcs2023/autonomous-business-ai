"""
Quick status check — verifies connectivity to Nevermined and shows agent info.
"""

import os
from dotenv import load_dotenv
from payments_py import Payments, PaymentOptions

load_dotenv()


def check_status():
    payments = Payments.get_instance(
        PaymentOptions(
            nvm_api_key=os.getenv("NVM_API_KEY", ""),
            environment=os.getenv("NVM_ENVIRONMENT", "sandbox"),
        )
    )

    plan_id = os.getenv("NVM_PLAN_ID", "")
    agent_id = os.getenv("NVM_AGENT_ID", "")

    print(f"Account:     {payments.account_address}")
    print(f"Environment: {os.getenv('NVM_ENVIRONMENT', 'sandbox')}")
    print(f"Agent ID:    {agent_id[:20]}..." if agent_id else "Agent ID:    Not set")
    print(f"Plan ID:     {plan_id[:20]}..." if plan_id else "Plan ID:     Not set")

    if plan_id:
        try:
            balance = payments.plans.get_plan_balance(plan_id)
            print(f"Balance:     {balance.balance if balance else 'N/A'}")
        except Exception as e:
            print(f"Balance:     Error — {e}")


if __name__ == "__main__":
    check_status()
