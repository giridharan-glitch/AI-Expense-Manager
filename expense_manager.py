import pandas as pd

FILE = "data/expenses.csv"

def add_expense(date, category, amount, description):

    new_expense = pd.DataFrame({
        "Date": [date],
        "Category": [category],
        "Amount": [amount],
        "Description": [description]
    })

    new_expense.to_csv(
        FILE,
        mode="a",
        header=False,
        index=False
    )

    print("Expense Added Successfully!")
def view_expenses():

    df = pd.read_csv(FILE)

    if df.empty:
        print("No expenses found.")
    else:
        print("\n=== Expense List ===")
        print(df.to_string(index=False))
def delete_expense(index):

    df = pd.read_csv(FILE)

    if index < 0 or index >= len(df):
        print("Invalid Expense ID")
        return

    df = df.drop(index)

    df.to_csv(FILE, index=False)

    print("Expense Deleted Successfully!") 



def edit_expense(index, date, category, amount, description):

    df = pd.read_csv(FILE)

    if index < 0 or index >= len(df):
        print("Invalid Expense ID")
        return

    df.loc[index, "Date"] = date
    df.loc[index, "Category"] = category.title()
    df.loc[index, "Amount"] = amount
    df.loc[index, "Description"] = description

    df.to_csv(FILE, index=False)

    print("Expense Updated Successfully!")     


def search_expenses(category):

    df = pd.read_csv(FILE)

    results = df[
        df["Category"].str.lower()
        == category.lower()
    ]

    if results.empty:
        print("No matching expenses found.")
    else:
        print("\n=== Search Results ===")
        print(
            results.to_string(index=False)
        )         