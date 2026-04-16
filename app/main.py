from fastapi import FastAPI
from .models import QuoteRequest, QuoteResponse
from .router import get_quote

app = FastAPI(title="FX Router")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/quote", response_model=QuoteResponse)
def quote(req: QuoteRequest) -> QuoteResponse:
    return get_quote(req)