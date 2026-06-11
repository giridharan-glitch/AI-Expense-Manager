from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)

from reportlab.lib.styles import getSampleStyleSheet

from datetime import datetime

import pandas as pd

def generate_pdf_report():

    df = pd.read_csv("data/expenses.csv")

    pdf = SimpleDocTemplate(
        "reports/expense_report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    # Title
    content.append(
        Paragraph(
            "AI Expense Manager Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 12))

    # Date & Time
    current_time = datetime.now()

    content.append(
        Paragraph(
            f"Generated On: {current_time}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 12))

    # Summary
    total = df["Amount"].sum()

    highest = df["Amount"].max()

    content.append(
        Paragraph(
            f"Total Spending: ₹{total}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Highest Expense: ₹{highest}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 12))

    # Category Summary
    content.append(
        Paragraph(
            "Category Summary",
            styles["Heading2"]
        )
    )

    summary = df.groupby(
        "Category"
    )["Amount"].sum()

    for category, amount in summary.items():

        content.append(
            Paragraph(
                f"{category}: ₹{amount}",
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 12))

    # Chart Image
    try:

        chart = Image(
            "charts/category_chart.png",
            width=400,
            height=250
        )

        content.append(chart)

        content.append(
            Spacer(1, 12)
        )

    except:

        content.append(
            Paragraph(
                "Chart not found.",
                styles["Normal"]
            )
        )

    # Expense Details
    content.append(
        Paragraph(
            "Expense Details",
            styles["Heading2"]
        )
    )

    for _, row in df.iterrows():

        line = (
            f"{row['Date']} | "
            f"{row['Category']} | "
            f"₹{row['Amount']} | "
            f"{row['Description']}"
        )

        content.append(
            Paragraph(
                line,
                styles["Normal"]
            )
        )

    pdf.build(content)

    print(
        "Professional PDF Report Generated!"
    )