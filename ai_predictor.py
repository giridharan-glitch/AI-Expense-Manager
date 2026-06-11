import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

FILE = "data/expenses.csv"

def predict_expense():

    df = pd.read_csv(FILE)

    if len(df) < 2:
        print("Need at least 2 expenses for prediction.")
        return

    X = np.array(
        range(len(df))
    ).reshape(-1,1)

    y = df["Amount"]

    model = LinearRegression()

    model.fit(X,y)

    next_expense = model.predict(
        [[len(df)]]
    )

    print(
        f"\nPredicted Next Expense: ₹{next_expense[0]:.2f}"
    )
import pandas as pd

def spending_suggestions():

    df = pd.read_csv("data/expenses.csv")

    total = df["Amount"].sum()

    category_totals = df.groupby("Category")["Amount"].sum()

    highest_category = category_totals.idxmax()
    highest_amount = category_totals.max()

    percentage = (highest_amount / total) * 100

    print("\n=== AI Suggestions ===")

    print(
        f"Highest spending category: {highest_category}"
    )

    print(
        f"{highest_category} accounts for {percentage:.1f}% of spending."
    )

    if percentage > 50:
        print(
            f"Suggestion: Consider reducing {highest_category} expenses."
        )
    else:
        print(
            "Your spending distribution looks balanced."
        )    