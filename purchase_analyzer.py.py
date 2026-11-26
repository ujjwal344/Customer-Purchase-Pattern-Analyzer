import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def load_and_clean_data(filename="orders.csv"):
    try:
        raw_df = pd.read_csv(filename, dtype=str)
    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Please place the file in the same folder.")
        return None

    valid_rows = []

    for index, row in raw_df.iterrows():
        row_num = index + 1
        amount_str = str(row["Amount"]).strip()

        try:
            amount_val = float(amount_str)
        except ValueError:
            print(f"Warning: Row {row_num} skipped - Amount must be a number.")
            continue

        if amount_val < 0:
            print(f"Warning: Row {row_num} skipped - Amount cannot be negative.")
            continue

        valid_rows.append({
            "OrderID": row["OrderID"].strip(),
            "Month": row["Month"].strip(),
            "Category": row["Category"].strip(),
            "Amount": amount_val
        })

    clean_df = pd.DataFrame(valid_rows)
    return clean_df


def show_monthly_spending(df):
    monthly = df.groupby("Month", sort=False)["Amount"].sum()
    total_spending = monthly.sum()

    print("\n--- Monthly Spending ---")
    for month, amount in monthly.items():
        print(f"{month} : Rs. {int(amount) if amount.is_integer() else round(amount, 2)}")

    print(f"Total: Rs. {int(total_spending) if total_spending.is_integer() else round(total_spending, 2)}")

    best_month = monthly.idxmax()
    best_amount = monthly.max()
    print(f"Best month: {best_month} (Rs. {int(best_amount) if best_amount.is_integer() else round(best_amount, 2)})")

    plt.figure(figsize=(7, 4))
    plt.bar(monthly.index, monthly.values, color="#3b82f6", width=0.5)
    plt.title("Monthly Customer Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.tight_layout()
    plt.show()


def show_order_statistics(df):
    amounts = np.array(df["Amount"], dtype=float)
    monthly = df.groupby("Month", sort=False)["Amount"].sum()

    best_month = monthly.idxmax()
    best_amount = monthly.max()

    print("\n--- Order Statistics ---")
    print(f"Orders analysed: {len(df)}")
    print(f"Mean order value: Rs. {np.mean(amounts):.2f}")
    print(f"Median order value: Rs. {np.median(amounts):.2f}")
    print(f"Best month: {best_month} (Rs. {int(best_amount) if best_amount.is_integer() else round(best_amount, 2)})")


def show_category_share(df):
    amounts = np.array(df["Amount"], dtype=float)
    category_totals = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
    grand_total = category_totals.sum()

    print("\n--- Category Share and Statistics ---")
    for category, amount in category_totals.items():
        share = (amount / grand_total) * 100
        amt_display = int(amount) if amount.is_integer() else round(amount, 2)
        print(f"{category} : Rs. {amt_display} ({share:.2f}%)")

    print(f"Mean order value: Rs. {np.mean(amounts):.2f}")
    print(f"Median order value: Rs. {np.median(amounts):.2f}")

    plt.figure(figsize=(6, 4))
    plt.pie(category_totals.values, labels=category_totals.index, autopct="%1.2f%%", startangle=90)
    plt.title("Spending Share by Category")
    plt.tight_layout()
    plt.show()


def main():
    df = load_and_clean_data("orders.csv")
    if df is None:
        return

    print(f"Valid orders analysed: {len(df)}")
    if df.empty:
        print("No valid order records available to analyse.")
        return

    while True:
        print("\n=== Customer Purchase Pattern Analyzer ===")
        print("1. Monthly spending")
        print("2. Order statistics")
        print("3. Category share and statistics")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            show_monthly_spending(df)
        elif choice == "2":
            show_order_statistics(df)
        elif choice == "3":
            show_category_share(df)
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()