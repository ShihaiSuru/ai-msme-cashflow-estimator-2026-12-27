#!/usr/bin/env python3
"""
AI MSME Cash Flow Estimator - Starter Script
===========================================
A practical demo for forecasting short-term cash flow for Indian MSMEs.

Focus areas:
- UPI / bank transaction patterns
- Open invoices (receivables)
- GST and other scheduled outflows
- Simple risk flagging and recommendations

This is intentionally lightweight so it can be extended with real data
feeds, machine learning models, or LLM-based analysis.
"""

from datetime import datetime, timedelta
from typing import List, Dict


# ---------------------------------------------------------------------------
# Sample data representing a typical small Indian MSME
# In a real system these would come from bank APIs, accounting software, or CSV uploads
# ---------------------------------------------------------------------------

sample_transactions: List[Dict] = [
    {"date": "2026-12-27", "type": "inflow", "amount": 85000, "source": "UPI - Customer A", "category": "sales"},
    {"date": "2026-12-28", "type": "outflow", "amount": 12000, "source": "Vendor payment", "category": "supplies"},
    {"date": "2026-12-29", "type": "outflow", "amount": 4500, "source": "Electricity bill", "category": "utilities"},
    {"date": "2026-12-30", "type": "inflow", "amount": 62000, "source": "UPI - Customer B", "category": "sales"},
    {"date": "2026-12-31", "type": "outflow", "amount": 18000, "source": "GST payment", "category": "tax"},
]

sample_invoices: List[Dict] = [
    {"customer": "Retail Store X", "amount": 145000, "due_date": "2027-01-15", "status": "open"},
    {"customer": "Distributor Y", "amount": 98000, "due_date": "2027-01-28", "status": "open"},
    {"customer": "Online Buyer Z", "amount": 32000, "due_date": "2027-01-05", "status": "open"},
]

# Starting cash balance (INR)
STARTING_BALANCE = 175000


def project_cash_flow(days: int = 30) -> List[Dict]:
    """
    Generate a simple day-by-day cash flow projection.
    Currently uses sample data + assumed collection rates.
    """
    today = datetime(2026, 12, 27)
    balance = STARTING_BALANCE
    projection = []

    # Simple assumption: 40% of open invoices are collected within the period
    # (real system would use historical collection patterns or AI models)
    expected_collections = sum(inv["amount"] for inv in sample_invoices) * 0.40

    for i in range(days):
        current_date = today + timedelta(days=i)
        date_str = current_date.strftime("%Y-%m-%d")

        daily_inflow = 0
        daily_outflow = 0

        # Add known transactions on this date
        for txn in sample_transactions:
            if txn["date"] == date_str:
                if txn["type"] == "inflow":
                    daily_inflow += txn["amount"]
                else:
                    daily_outflow += txn["amount"]

        # Spread expected collections evenly across the month (simplified)
        if i > 0 and i % 7 == 0:  # weekly collection assumption
            daily_inflow += expected_collections / 4

        # Recurring monthly costs approximation (rent, salaries, etc.)
        if i == 5:  # example: salary day
            daily_outflow += 65000

        balance += daily_inflow - daily_outflow

        projection.append({
            "date": date_str,
            "inflow": round(daily_inflow),
            "outflow": round(daily_outflow),
            "balance": round(balance),
            "risk": balance < 50000  # flag if balance drops below safety threshold
        })

    return projection


def generate_recommendations(projection: List[Dict]) -> List[str]:
    """
    Produce practical recommendations based on the projection.
    In a full product these could be enhanced by an LLM.
    """
    recs = []
    min_balance = min(p["balance"] for p in projection)
    shortfall_days = [p for p in projection if p["risk"]]

    if min_balance < 0:
        recs.append("Critical: Projected negative balance. Prioritize immediate collections and delay non-essential payments.")
    elif min_balance < 50000:
        recs.append("Warning: Cash buffer is thin. Accelerate follow-ups on open invoices due in the next 15 days.")

    if shortfall_days:
        recs.append(f"Risk windows identified on {len(shortfall_days)} day(s). Consider short-term working capital or invoice discounting.")

    # GST-related suggestion
    gst_txns = [t for t in sample_transactions if t.get("category") == "tax"]
    if gst_txns:
        recs.append("GST outflow detected. Ensure input tax credit is maximized and payment is timed after major collections where possible.")

    recs.append("Next step: Upload real bank/UPI statement (CSV) to replace sample data for accurate forecasting.")
    recs.append("Explore NBFC / bank working capital products if shortfalls persist beyond 15 days.")

    return recs


def main():
    print("=" * 60)
    print("AI MSME Cash Flow Estimator - Demo")
    print("Tailored for Indian Micro, Small & Medium Enterprises")
    print("=" * 60)
    print(f"Starting balance: ₹{STARTING_BALANCE:,}")
    print()

    projection = project_cash_flow(days=30)

    print("30-Day Cash Flow Projection (sample):")
    print("-" * 60)
    print(f"{'Date':<12} {'Inflow':>10} {'Outflow':>10} {'Balance':>12} {'Risk'}")
    print("-" * 60)

    for day in projection[:10]:  # show first 10 days for brevity
        risk_flag = "YES" if day["risk"] else ""
        print(f"{day['date']:<12} {day['inflow']:>10,} {day['outflow']:>10,} {day['balance']:>12,} {risk_flag}")

    print("... (full 30-day data available in code)")
    print()

    print("Key Insights & Recommendations:")
    print("-" * 60)
    for i, rec in enumerate(generate_recommendations(projection), 1):
        print(f"{i}. {rec}")

    print()
    print("This is a starter demo. Extend with real data pipelines, ML models,")
    print("or LLM analysis for production use.")
    print("=" * 60)


if __name__ == "__main__":
    main()
