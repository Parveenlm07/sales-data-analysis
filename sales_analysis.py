from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def main():
    data = {
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Sales": [45000, 52000, 48000, 65000, 72000, 81000],
        "Profit": [8000, 9500, 7000, 12000, 15000, 18000],
        "Product": ["Mobile", "Laptop", "Mobile", "TV", "Laptop", "TV"],
    }
    df = pd.DataFrame(data)

    print("Total Sales:", df["Sales"].sum())
    print("Total Profit:", df["Profit"].sum())
    print("Best Month:")
    print(df.sort_values("Sales", ascending=False).head(1).to_string(index=False))

    plt.bar(df["Month"], df["Sales"])
    plt.title("Monthly Sales - Parveen Lm")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.tight_layout()
    chart_path = Path(__file__).with_name("monthly_sales.png")
    plt.savefig(chart_path)
    print(f"Chart saved to {chart_path.name}")


if __name__ == "__main__":
    main()
