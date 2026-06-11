import pandas as pd
import matplotlib.pyplot as plt

FILE = "data/expenses.csv"

def total_spending():

    df = pd.read_csv(FILE)

    total = df["Amount"].sum()

    print(f"\nTotal Spending: ₹{total}")


def highest_expense():

    df = pd.read_csv(FILE)

    max_expense = df["Amount"].max()

    print(f"Highest Expense: ₹{max_expense}")
def category_summary():

    df = pd.read_csv(FILE)

    summary = df.groupby(
        "Category"
    )["Amount"].sum()

    print("\nCategory Summary:")
    print(summary)    
def category_chart():

    df = pd.read_csv(FILE)

    summary = df.groupby(
        "Category"
    )["Amount"].sum()

    plt.figure(figsize=(8,5))

    summary.plot(kind="bar")

    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("charts/category_chart.png") 
    plt.show()

def check_budget():

    df = pd.read_csv(FILE)

    total_spent = df["Amount"].sum()

    with open("budget.txt", "r") as file:
        budget = float(file.read())

    remaining = budget - total_spent

    print("\n=== Budget Status ===")
    print(f"Budget: ₹{budget}")
    print(f"Spent: ₹{total_spent}")

    if remaining >= 0:
        print(f"Remaining: ₹{remaining}")
    else:
        print(f"⚠️ Budget Exceeded by ₹{abs(remaining)}")       