# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 5
# Question: 5.2

"""Multi-Chart Student Performance Report (Pandas + Matplotlib)"""
import matplotlib
matplotlib.use("Agg")          # save to files without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]


def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"


def build_df():
    rng = np.random.default_rng(42)
    n = 24
    df = pd.DataFrame(rng.integers(30, 100, size=(n, 5)), columns=SUBJECTS)
    df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, n + 1)])
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / 5
    df["Grade"] = df["Percentage"].apply(grade)
    return df


def main():
    df = build_df()
    print(df.to_string(index=False))
    averages = df[SUBJECTS].mean()
    print("\nSubject averages:\n", averages.round(2))

    # (a) Bar chart
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = plt.cm.viridis(np.linspace(0.15, 0.85, len(SUBJECTS)))
    bars = ax.bar(SUBJECTS, averages, color=colors, edgecolor="black", label="Average marks")
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8,
                f"{b.get_height():.1f}", ha="center", fontweight="bold")
    ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
    ax.set_xlabel("Subject"); ax.set_ylabel("Average Marks"); ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.6); ax.legend()
    fig.tight_layout(); fig.savefig("bar_chart.png", dpi=300); plt.close(fig)

    # (b) Pie chart with exploded top slice
    counts = df["Grade"].value_counts().reindex(list("ABCDF")).dropna()
    explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, *_ = ax.pie(counts, labels=counts.index, explode=explode, autopct="%1.1f%%",
                        startangle=90, shadow=True,
                        colors=plt.cm.Set2(np.arange(len(counts))))
    ax.legend(wedges, [f"Grade {g} ({c})" for g, c in counts.items()],
              title="Grades", loc="lower right")
    ax.set_title("Grade Distribution", fontsize=14, fontweight="bold")
    fig.tight_layout(); fig.savefig("pie_chart.png", dpi=300); plt.close(fig)

    # (c) Histogram
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, color="#3498db", edgecolor="black", label="Students")
    ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
               label=f"Mean = {df['Percentage'].mean():.1f}%")
    ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
    ax.set_xlabel("Percentage"); ax.set_ylabel("Number of Students")
    ax.grid(linestyle="--", alpha=0.6); ax.legend()
    fig.tight_layout(); fig.savefig("histogram.png", dpi=300); plt.close(fig)

    print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")


if __name__ == "__main__":
    main()
