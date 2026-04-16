###### Hardcoded markets
from ..models import Market

RAW_MARKETS = [
    {"base": "EUR", "quote": "USD",  "rate": 1.10,     "fee": 0.001},
    {"base": "USD", "quote": "EUR",  "rate": 0.9091,   "fee": 0.001},

    {"base": "USD", "quote": "USDT", "rate": 1.0000,   "fee": 0.0005},
    {"base": "USDT","quote": "USD",  "rate": 0.9995,   "fee": 0.0005},

    {"base": "EUR", "quote": "USDT", "rate": 1.0950,   "fee": 0.0015},
    {"base": "USDT","quote": "EUR",  "rate": 0.9130,   "fee": 0.0015},

    {"base": "BTC", "quote": "USDT", "rate": 43000.0,  "fee": 0.0007},
    {"base": "USDT","quote": "BTC",  "rate": 1/43050.0,"fee": 0.0007},

    {"base": "ETH", "quote": "USDT", "rate": 2300.0,   "fee": 0.0007},
    {"base": "USDT","quote": "ETH",  "rate": 1/2310.0, "fee": 0.0007},

    {"base": "EUR", "quote": "BTC",  "rate": 1/39000.0,"fee": 0.0012},
    {"base": "BTC", "quote": "EUR",  "rate": 38500.0,  "fee": 0.0012},
]

MARKETS = [Market(**m) for m in RAW_MARKETS]