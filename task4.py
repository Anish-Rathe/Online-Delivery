from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "Dataset.csv"


def main() -> None:
    df = pd.read_csv(DATASET_PATH, encoding="utf-8-sig")
    df = df.dropna(subset=["Has Online delivery", "Aggregate rating"])

    total_restaurants = len(df)
    order = ["Yes", "No"]

    rows = []
    for status in order:
        sub = df[df["Has Online delivery"] == status]
        rated_sub = sub[sub["Aggregate rating"] > 0]
        unrated_count = int((sub["Aggregate rating"] == 0).sum())
        rows.append(
            {
                "Online Delivery": status,
                "Count": len(sub),
                "Percentage": (len(sub) / total_restaurants) * 100,
                "Unrated Count": unrated_count,
                "Unrated %": (unrated_count / len(sub)) * 100 if len(sub) else 0.0,
                "Avg Rating (All)": sub["Aggregate rating"].mean(),
                "Rated Count": len(rated_sub),
                "Avg Rating (Rated Only)": rated_sub["Aggregate rating"].mean(),
            }
        )

    summary_df = pd.DataFrame(rows)
    print(f"Online Delivery Analysis (n={total_restaurants:,}):")
    print(summary_df.to_string(index=False))

    summary_df.to_csv(BASE_DIR / "online_delivery_analysis.csv", index=False, encoding="utf-8")

    # Pie Chart — Delivery Distribution (fix clipped labels with generous figure + bbox_inches)
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(
        summary_df["Percentage"],
        labels=["Online Delivery\n(Yes)", "No Online Delivery\n(No)"],
        autopct="%1.1f%%",
        colors=["lightgreen", "lightcoral"],
        startangle=140,
        textprops={"fontsize": 10},
    )
    ax.set_title("Distribution of Online Delivery")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "online_delivery_pie_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Grouped Bar Chart — All vs Rated-Only Average Ratings (highlights unrated bias reversal)
    labels = ["Online Delivery (Yes)", "No Online Delivery (No)"]
    x = np.arange(len(labels))
    width = 0.35

    fig, ax = plt.subplots(figsize=(8, 5.5))
    bars_all = ax.bar(
        x - width / 2,
        summary_df["Avg Rating (All)"],
        width,
        label="All Restaurants (incl. 0.0 unrated)",
        color="salmon",
    )
    bars_rated = ax.bar(
        x + width / 2,
        summary_df["Avg Rating (Rated Only)"],
        width,
        label="Rated Only (rating > 0)",
        color="mediumseagreen",
    )

    ax.set_title("Average Rating by Online Delivery (All vs Rated Only)")
    ax.set_ylabel("Average Rating")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 5.0)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()

    for bars, count_col in [(bars_all, "Count"), (bars_rated, "Rated Count")]:
        for bar, cnt in zip(bars, summary_df[count_col]):
            val = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                val + 0.08,
                f"{val:.2f}\n(n={cnt:,})",
                ha="center",
                va="bottom",
                fontsize=8.5,
            )

    fig.tight_layout()
    fig.savefig(BASE_DIR / "online_delivery_rating_comparison.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
