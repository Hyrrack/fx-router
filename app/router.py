import math
from .models import QuoteRequest, QuoteResponse, Market
from .data.markets import MARKETS
# {"base": "EUR", "quote": "USD",  "rate": 1.10,  "fee": 0.001},

def get_quote(req: QuoteRequest, markets: list[Market] = MARKETS)-> QuoteResponse:
    weighted_edges = build_weighted_edges(markets)
    currencies = get_currencies(markets)
    dist, prev = bellman_ford(req.from_currency.upper(), currencies, weighted_edges)
    path = get_path(prev, req.to_currency.upper(), req.from_currency.upper())
    tot_effective_rate = math.exp(-dist[req.to_currency.upper()])
    output_amount = req.amount * tot_effective_rate
    rate = output_amount / req.amount
    explanation_path = ""
    for c in path:
        explanation_path += (c + "→")
    
    return QuoteResponse(
        path=path,
        input_amount=req.amount,
        output_amount=output_amount,
        rate=rate,
        total_fee=0, # not implemeted
        explanation=f"Chosen path {explanation_path[:-1]}, {len(path)-1} hops, effective rate after fees {tot_effective_rate}"
    )

def get_currencies(markets: list[Market]) -> set[str]:
    currencies: set[str] = set()
    for m in markets:
        currencies.add(m.base)
        currencies.add(m.quote)
    return currencies

def build_weighted_edges(markets: list[Market]):
    weighted_edges = []
    for m in markets:
        if(m.fee >= 1.0 or m.rate <= 0):
            raise ValueError(f"Invalid market: {m.base}->{m.quote}, rate={m.rate}, fee={m.fee}")
        effective_rate = m.rate * (1 - m.fee)
        edge_weight = -math.log(effective_rate)
        weighted_edges.append((m.base, m.quote, edge_weight))
    return weighted_edges

def bellman_ford(src, nodes, weighted_edges):
    n = len(nodes)
    prev = {c: None for c in nodes}
    dist = {c: float("inf") for c in nodes}
    dist[src] = 0.0
    for _ in range(n-1):
        updated = False
        for u, v, w in weighted_edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                updated = True
                dist[v] = dist[u] + w
                prev[v] = u
        if updated == False:
            break
    return dist, prev

def get_path(prev, target, source):
    path = [target]
    current = target
    while current != source:
        if prev[current] == None:
            raise ValueError(f"No route from {source} to {target}")
        path.append(prev[current])
        current = prev[current]
    path.reverse()
    return path