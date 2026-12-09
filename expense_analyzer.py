from collections import defaultdict


def calculate_category_totals(expenses):
    """Aggregate expense amounts by category."""
    totals = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += item["amount"]
    return dict(totals)


def find_highest_expense(expenses):
    """Return the single expense dictionary with the highest amount."""
    if not expenses:
        return None
    return max(expenses, key=lambda x: x["amount"])


def generate_summary_report(expenses):
    """Print a formatted spending breakdown and top expense item."""
    if not expenses:
        print("No expense records available.")
        return

    total_spent = sum(item["amount"] for item in expenses)
    category_totals = calculate_category_totals(expenses)
    top_expense = find_highest_expense(expenses)

    print("--- Expense Summary Report ---")
    print(f"Total Transactions: {len(expenses)}")
    print(f"Total Spent: INR {total_spent:.2f}\n")

    print("Category Breakdown:")
    for category, amount in sorted(category_totals.items()):
        percentage = (amount / total_spent) * 100
        print(f"  - {category}: INR {amount:.2f} ({percentage:.1f}%)")

    if top_expense:
        print(
            f"\nHighest Single Expense: {top_expense['title']} "
            f"(INR {top_expense['amount']:.2f} under {top_expense['category']})"
        )


if __name__ == "__main__":
    sample_expenses = [
        {"title": "Textbooks & Lab Manual", "category": "Academics", "amount": 1450.00},
        {"title": "Monthly Mess Pass", "category": "Food", "amount": 3200.00},
        {"title": "Local Commute", "category": "Transport", "amount": 650.00},
        {"title": "Cloud Certification Guide", "category": "Academics", "amount": 850.00},
        {"title": "Dinner Outing", "category": "Food", "amount": 480.00},
    ]

    generate_summary_report(sample_expenses)
