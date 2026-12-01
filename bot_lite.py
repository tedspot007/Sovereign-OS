import os
import requests
import pandas as pd
from datetime import datetime

# ==============================================================================
# SOVEREIGN-OS: The Open-Source Framework for Disciplined Trading
# ==============================================================================
# This is a "Lite" implementation of the Sovereign Intelligence Framework.
# It provides the structural guardrails for AI Agents to avoid "Gambling"
# and move toward "Institutional Auditing."
# ==============================================================================

class SovereignOS:
    def __init__(self, signal_url="https://tedspot007.github.io/Sovereign-Signals/signals.json"):
        self.signal_url = signal_url
        self.price_floor = 3.0
        self.price_ceiling = 15.0
        self.min_market_cap = 500_000_000

    def get_sovereign_signals(self):
        """Fetches the latest audited signals from the Sovereign Feed."""
        try:
            response = requests.get(self.signal_url)
            if response.status_code == 200:
                data = response.json()
                return data.get('signals', [])
            return []
        except Exception as e:
            print(f"Error fetching signals: {e}")
            return []

    def sober_audit(self, symbol, price, market_cap, sma_9):
        """
        The Core Guardrail Logic.
        Returns (bool, reason)
        """
        if not (self.price_floor <= price <= self.price_ceiling):
            return False, f"VETO: Price ${price} outside Sovereign Range"

        if market_cap < self.min_market_cap:
            return False, f"VETO: Market Cap below ${self.min_market_cap}"

        if price <= sma_9:
            return False, f"VETO: Price below SMA9 (Bearish Trend)"

        return True, "APPROVED"

if __name__ == "__main__":
    print("--- Sovereign-OS Lite Loading ---")
    os_bot = SovereignOS()
    signals = os_bot.get_sovereign_signals()

    if not signals:
        print("No active Sovereign signals found. Awaiting alpha.")
    else:
        print(f"Found {len(signals)} audited signals:")
        for s in signals:
            print(f"✅ {s['symbol']} | Price: ${s['price']} | Signal: {s['signal_type']}")
    print("---------------------------------")
