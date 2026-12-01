# ⚙️ Sovereign-OS: The Open-Source Framework for Disciplined Trading

[![License](https://img.shields.io/badge/License-MIT-blue)]
[![Python](https://img.shields.io/badge/Python-3.10+-green)]
[![Framework](https://img.shields.io/badge/Mandate-Sober--Audit-orange)]

**Sovereign-OS** is a lightweight, open-source implementation of the Sovereign Intelligence Framework. It is designed to transform "Gambling Bots" into "Institutional Auditing Engines."

## 🧠 The Philosophy
Most trading bots fail because they chase hype and ignore risk. **Sovereign-OS** operates on a different principle: **The Sober Audit**. 

Instead of searching for "moonshots," the framework filters for high-liquidity, trend-aligned assets within a specific volatility window ($3 - $15). If a stock doesn't pass the audit, the bot doesn't trade. Period.

## 🛠️ Core Features
- **Signal Integration**: Natively connects to the [Sovereign Signal Feed](https://tedspot007.github.io/Sovereign-Signals/signals.json) to pull pre-audited alpha.
- **Sober Guardrails**: Hard-coded constraints on Price, Market Cap, and Trend (SMA 9).
- **Agent-Ready**: Designed to be plugged into LLMs (GPT-4, Claude, etc.) as a structural logic layer.

## 🚀 Quick Start

### 1. Installation
```bash
pip install requests pandas numpy
```

### 2. Execution
Run the lite bot to see current Sovereign-approved signals:
```bash
python bot_lite.py
```

## 🛡️ The Guardrails
The framework enforces the following non-negotiables:
- **Price Floor**: $3.00
- **Price Ceiling**: $15.00
- **Market Cap**: $\ge$ $500M
- **Trend Anchor**: Price $>$ 9-Day SMA

## 💎 Upgrade to Sovereign Premium
Sovereign-OS is the engine, but the **Premium Feed** is the fuel. For daily updates, deep-dive insider clusters, and high-priority alerts, join the Sovereign Premium community.

👉 **[Get Premium Access & The Sovereign Prompt Here]**

---
*Stay Disciplined. Stay Sovereign. Absolute Excellence.*
