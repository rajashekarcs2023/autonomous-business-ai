"""
Setup — registers agent + payment plan on Nevermined and writes
the resulting IDs back into .env automatically.

Run: python setup.py
"""

import os
import re
import urllib3
from dotenv import load_dotenv
from payments_py import Payments, PaymentOptions
from payments_py.plans import get_erc20_price_config, get_fixed_credits_config, get_free_price_config
from payments_py.common.types import PlanMetadata

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()

# USDC on Base Sepolia (sandbox testnet)
USDC_ADDRESS = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"

payments = Payments.get_instance(
    PaymentOptions(
        nvm_api_key=os.getenv("NVM_API_KEY", ""),
        environment=os.getenv("NVM_ENVIRONMENT", "sandbox"),
    )
)

print(f"Connected as: {payments.account_address}")
print("Registering agent and payment plan...")

result = payments.agents.register_agent_and_plan(
    agent_metadata={
        "name": "Autonomous Business AI",
        "description": "AI agent that answers queries",
        "tags": ["ai", "analysis"],
    },
    agent_api={
        "endpoints": [{"POST": "http://localhost:4000/ask"}],
        "agentDefinitionUrl": "http://localhost:4000/openapi.json",
    },
    plan_metadata={
        "name": "Basic Plan",
        "description": "10 credits for 1 USDC",
    },
    price_config=get_erc20_price_config(
        1_000_000,      # 1 USDC (6 decimals)
        USDC_ADDRESS,
        payments.account_address,
    ),
    credits_config=get_fixed_credits_config(10, 1),
    access_limit="credits",
)

agent_id = result["agentId"]
plan_id = result["planId"]

# Also register a free trial plan for testing
print("Registering free trial plan...")
trial_result = payments.plans.register_credits_trial_plan(
    plan_metadata=PlanMetadata(name="Free Trial", description="10 free credits for testing"),
    price_config=get_free_price_config(),
    credits_config=get_fixed_credits_config(10, 1),
)
trial_plan_id = trial_result["planId"]

# Attach free trial plan to the same agent
payments.agents.add_plan_to_agent(plan_id=trial_plan_id, agent_id=agent_id)

print(f"\nAgent ID:       {agent_id}")
print(f"Plan ID:        {plan_id}")
print(f"Trial Plan ID:  {trial_plan_id}")

# Write IDs back into .env
env_path = ".env"
with open(env_path, "r") as f:
    content = f.read()

content = re.sub(r"NVM_PLAN_ID=.*", f"NVM_PLAN_ID={trial_plan_id}", content)
content = re.sub(r"NVM_AGENT_ID=.*", f"NVM_AGENT_ID={agent_id}", content)

with open(env_path, "w") as f:
    f.write(content)

print(f"\n.env updated with Agent ID and Plan ID. You're ready to run seller.py!")
