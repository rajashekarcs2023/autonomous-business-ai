"""
Token management utilities for x402 payment tokens.
"""

from payments_py import Payments


def get_or_refresh_token(payments: Payments, plan_id: str) -> str:
    balance = payments.plans.get_plan_balance(plan_id)
    if not balance or not balance.is_subscriber or balance.balance == 0:
        payments.plans.order_plan(plan_id)

    result = payments.x402.get_x402_access_token(plan_id)
    return result["accessToken"]
