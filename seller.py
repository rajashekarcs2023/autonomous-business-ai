"""
Seller Agent — protected with Nevermined x402 payment middleware.
Run: python seller.py
"""

import os
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from payments_py import Payments, PaymentOptions
from payments_py.x402.fastapi import PaymentMiddleware

load_dotenv()

payments = Payments.get_instance(
    PaymentOptions(
        nvm_api_key=os.getenv("NVM_API_KEY", ""),
        environment=os.getenv("NVM_ENVIRONMENT", "sandbox"),
    )
)

PLAN_ID = os.getenv("NVM_PLAN_ID", "")

app = FastAPI()


class AskRequest(BaseModel):
    query: str


# Protect /ask — costs 1 credit per call
app.add_middleware(
    PaymentMiddleware,
    payments=payments,
    routes={"POST /ask": {"plan_id": PLAN_ID, "credits": 1}},
)


@app.get("/health")
async def health_check() -> dict:
    return {"status": "ok", "agent": "seller"}

@app.post("/ask")
async def ask(body: AskRequest) -> dict:
    return {"answer": f"You asked: '{body.query}'. Here is your result!"}


if __name__ == "__main__":
    print(f"Seller running on http://localhost:4000")
    print(f"Plan ID: {PLAN_ID}")
    uvicorn.run(app, host="0.0.0.0", port=4000)
