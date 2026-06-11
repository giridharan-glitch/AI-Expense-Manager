from expense_manager import (
    add_expense,
    view_expenses,
    edit_expense,
    delete_expense,
    search_expenses
)

from analytics import (
    total_spending,
    highest_expense,
    category_summary,
    category_chart,
    check_budget
)

from ai_predictor import (
    predict_expense,
    spending_suggestions
)

from pdf_report import generate_pdf_report


while True:

    print("\n=== AI Expense Manager ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Analytics")
    print("6. Category Chart")
    print("7. Predict Next Expense")
    print("8. Check Budget")
    print("9. AI Suggestions")
    print("10. Generate PDF Report")
    print("11. Search Expenses")
    print("12. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        date = input("Enter Date (YYYY-MM-DD): ")
        category = input("Enter Category: ")
        amount = float(input("Enter Amount: "))
        description = input("Enter Description: ")

        add_expense(
            date,
            category,
            amount,
            description
        )

    elif choice == "2":

        view_expenses()

    elif choice == "3":

        view_expenses()

        index = int(
            input("Enter Expense ID to Edit: ")
        )

        date = input(
            "Enter New Date (YYYY-MM-DD): "
        )

        category = input(
            "Enter New Category: "
        )

        amount = float(
            input("Enter New Amount: ")
        )

        description = input(
            "Enter New Description: "
        )

        edit_expense(
            index,
            date,
            category,
            amount,
            description
        )

    elif choice == "4":

        view_expenses()

        index = int(
            input(
                "Enter Expense ID to Delete: "
            )
        )

        delete_expense(index)

    elif choice == "5":

        print("\n=== Analytics ===")

        total_spending()
        highest_expense()
        category_summary()

    elif choice == "6":

        category_chart()

    elif choice == "7":

        predict_expense()

    elif choice == "8":

        check_budget()

    elif choice == "9":

        spending_suggestions()

    elif choice == "10":

        generate_pdf_report()

    elif choice == "11":

        category = input(
            "Enter Category to Search: "
        )

        search_expenses(category)

    elif choice == "12":

        print("Goodbye!")
        break

    else:

        print("Invalid Choice. Try Again.")