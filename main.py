"""Daily Solana Research Formula - variant B (on-chain-first screen).

Writes the workflow formula to /output/entry.txt (1-600 chars, per the gate).
Deterministic: no network, no secrets, no randomness.
"""

import os

STEPS = [
    "On-chain-first daily loop, 06:30 UTC:",
    "1) Helius webhooks stream SOL transfers, new Raydium/Orca pools, "
    "LP adds and removes.",
    "2) Screen: RugCheck API honeypot check, LP locked >80%, top-10 "
    "holders <35%, mint and freeze revoked.",
    "3) Score momentum: DexScreener 1h volume 3x the 24h median plus "
    "price +15%; a GLM-4.6 pass flags narrative risk before alerting.",
    "4) Alert Telegram only on pass-all with score 7/10 or higher; "
    "4h cooldown per token, max 5 alerts a day.",
    "5) Fallbacks: Birdeye mirror feed, 2 retries, RPC timeout queues "
    "the run for the next cycle.",
]


def build_entry() -> str:
    return " ".join(STEPS).strip()


def main() -> None:
    text = build_entry()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} outside 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
