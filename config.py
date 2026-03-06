"""
Centralized configuration for the autonomous business AI agents.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    NVM_API_KEY = os.getenv("NVM_API_KEY", "")
    NVM_SUBSCRIBER_API_KEY = os.getenv("NVM_SUBSCRIBER_API_KEY", "")
    NVM_ENVIRONMENT = os.getenv("NVM_ENVIRONMENT", "sandbox")
    NVM_PLAN_ID = os.getenv("NVM_PLAN_ID", "")
    NVM_AGENT_ID = os.getenv("NVM_AGENT_ID", "")
    SELLER_HOST = os.getenv("SELLER_HOST", "0.0.0.0")
    SELLER_PORT = int(os.getenv("SELLER_PORT", "4000"))

config = Config()
