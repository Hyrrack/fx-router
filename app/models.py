from pydantic import BaseModel, Field
from typing import List


class QuoteRequest(BaseModel):
    from_currency: str = Field(..., min_length=2, max_length=10, description="Base currency, e.g. EUR")
    to_currency: str = Field(..., min_length=2, max_length=10, description="Quote currency, e.g. USDT")
    amount: float = Field(..., gt=0, description="Amount in from_currency")


class QuoteResponse(BaseModel):
    path: List[str]                     # e.g. ["EUR", "USD", "USDT"]
    input_amount: float                 # amount you requested
    output_amount: float                # estimated output after fees
    rate: float                         # output_amount / input_amount
    total_fee: float                    # in from_currency or quote currency, you decide, be consistent
    explanation: str                    # short human-readable reason

class Market(BaseModel):
    base: str
    quote: str
    rate: float
    fee: float