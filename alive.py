"""Is your coin alive? Shows what people pay to use it and how many new coins are still to come.
Live numbers, no key: fees from DefiLlama, supply from CoinGecko.

python alive.py                      ETH SOL TRX XRP ADA SUI AVAX DOGE
python alive.py BTC NEAR APT         any of: BTC ETH SOL TRX XRP ADA SUI AVAX DOGE NEAR APT LTC XLM HBAR ALGO POL
"""
import json, sys, urllib.request
COINS = {"BTC": ("bitcoin", "Bitcoin"), "ETH": ("ethereum", "Ethereum"), "SOL": ("solana", "Solana"), "TRX": ("tron", "Tron"), "XRP": ("ripple", "XRPL"), "ADA": ("cardano", "Cardano"),
         "SUI": ("sui", "Sui"), "AVAX": ("avalanche-2", "Avalanche"), "DOGE": ("dogecoin", "Doge"), "NEAR": ("near", "Near"), "APT": ("aptos", "Aptos"),
         "LTC": ("litecoin", "Litecoin"), "XLM": ("stellar", "Stellar"), "HBAR": ("hedera-hashgraph", "Hedera"), "ALGO": ("algorand", "Algorand"), "POL": ("polygon-ecosystem-token", "Polygon")}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "coin-alive"}), timeout=40) as r: return json.load(r)
def short(v):
    for n, s in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= n: return f"${v / n:.1f}{s}"
    return f"${v:.0f}"
def table(ask):
    fees = {p["name"]: p.get("total30d") or 0 for p in get("https://api.llama.fi/overview/fees?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true")["protocols"] if p.get("category") == "Chain"}
    cg = {c["id"]: c for c in get("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=" + ",".join(COINS[a][0] for a in ask))}
    out = []
    for a in ask:
        c, fee = cg[COINS[a][0]], fees.get(COINS[a][1], 0)
        end = c["max_supply"] or c["total_supply"]
        out.append((a, fee, c["market_cap"], c["market_cap"] / (fee * 12) if fee else None, c["circulating_supply"] / end, bool(c["max_supply"])))
    return sorted(out, key=lambda r: -r[1])
if __name__ == "__main__":
    ask = [a.upper() for a in sys.argv[1:]] or ["ETH", "SOL", "TRX", "XRP", "ADA", "SUI", "AVAX", "DOGE"]
    if any(a not in COINS for a in ask): sys.exit("I know only: " + " ".join(COINS))
    print(f"{'coin':<6}{'paid to use it, 30 days':>25}{'worth':>10}{'years of fees':>15}{'coins already out':>19}{'end of new coins':>18}")
    for a, fee, cap, years, out, limit in table(ask):
        print(f"{a:<6}{short(fee):>25}{short(cap):>10}{format(round(years), ',') if years else 'none':>15}{out:>19.0%}{'yes' if limit else 'no limit':>18}")
    print("\nyears of fees = how many years of today's fees the whole coin costs. Smaller is better.")
