#!/usr/bin/env python3
"""Staking Calculator - Calculate staking yields across crypto assets.

Compare staking rewards, APY, and compound interest across protocols.
Pure Python, zero dependencies.

Usage:
    python staking-calculator.py               # View all staking options
    python staking-calculator.py --calculate ETH --apy 4.5 --days 365
    python staking-calculator.py --compound ETH --apy 4.5 --days 365
    python staking-calculator.py --compare      # Compare protocols
    python staking-calculator.py --export        # JSON export

Support: https://github.com/will-work-for-bitcoin/staking-calculator
BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""

import sys
import json
import urllib.request
from datetime import datetime

# Common staking options (sample data)
STAKING_OPTIONS = [
    {"asset": "ETH", "protocol": "Lido", "apy": 3.8, "type": "Liquid Staking"},
    {"asset": "ETH", "protocol": "Rocket Pool", "apy": 4.2, "type": "Liquid Staking"},
    {"asset": "ETH", "protocol": "Native", "apy": 4.5, "type": "Direct Staking"},
    {"asset": "SOL", "protocol": "Marinade", "apy": 7.5, "type": "Liquid Staking"},
    {"asset": "SOL", "protocol": "Jito", "apy": 8.2, "type": "Liquid Staking"},
    {"asset": "ATOM", "protocol": "Cosmos Hub", "apy": 18.0, "type": "Direct Staking"},
    {"asset": "DOT", "protocol": "Polkadot", "apy": 12.5, "type": "Direct Staking"},
    {"asset": "ADA", "protocol": "Cardano", "apy": 4.5, "type": "Direct Staking"},
    {"asset": "AVAX", "protocol": "Avalanche", "apy": 8.5, "type": "Direct Staking"},
    {"asset": "MATIC", "protocol": "Polygon", "apy": 5.0, "type": "Direct Staking"},
]

def calculate_staking(amount, apy, days):
    """Simple staking calculation"""
    annual_rewards = amount * (apy / 100)
    daily_rewards = annual_rewards / 365
    total_rewards = daily_rewards * days
    return {
        "principal": amount,
        "apy": apy,
        "days": days,
        "total_rewards": total_rewards,
        "total": amount + total_rewards,
        "daily_rewards": daily_rewards
    }

def calculate_compound(amount, apy, days, compound_days=1):
    """Compound interest calculation"""
    periods = days / compound_days
    rate = (apy / 100) / (365 / compound_days)
    final = amount * (1 + rate) ** periods
    return {
        "principal": amount,
        "apy": apy,
        "days": days,
        "compound_period_days": compound_days,
        "final_amount": final,
        "total_earned": final - amount,
        "effective_apy": (final / amount - 1) * (365 / days) * 100
    }

def display_options():
    """Display staking options"""
    print("🥩 STAKING CALCULATOR")
    print("=" * 60)
    print(f"  Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    print(f"  {'Asset':<8} {'Protocol':<15} {'APY':>8} {'Type':<20}")
    print(f"  {'─'*8} {'─'*15} {'─'*8} {'─'*20}")
    
    for opt in STAKING_OPTIONS:
        print(f"  {opt['asset']:<8} {opt['protocol']:<15} {opt['apy']:>7.1f}% {opt['type']:<20}")
    
    print(f"\n  💰 BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")
    print(f"  📦 Source: https://github.com/will-work-for-bitcoin/staking-calculator")

def main():
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "--calculate":
            asset = sys.argv[2] if len(sys.argv) > 2 else "ETH"
            apy = float(sys.argv[4]) if len(sys.argv) > 4 else 4.5
            days = int(sys.argv[6]) if len(sys.argv) > 6 else 365
            amount = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].replace('.','',1).isdigit() else 1
            result = calculate_staking(amount, apy, days)
            print(json.dumps(result, indent=2))
        elif cmd == "--compound":
            asset = sys.argv[2] if len(sys.argv) > 2 else "ETH"
            apy = float(sys.argv[4]) if len(sys.argv) > 4 else 4.5
            days = int(sys.argv[6]) if len(sys.argv) > 6 else 365
            amount = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].replace('.','',1).isdigit() else 1
            result = calculate_compound(amount, apy, days)
            print(json.dumps(result, indent=2))
        elif cmd == "--compare":
            sorted_opts = sorted(STAKING_OPTIONS, key=lambda x: x['apy'], reverse=True)
            print(json.dumps(sorted_opts, indent=2))
        elif cmd == "--export":
            print(json.dumps(STAKING_OPTIONS, indent=2))
    else:
        display_options()

if __name__ == "__main__":
    main()
