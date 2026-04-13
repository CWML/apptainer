"""
Reproducible Biomedical Data Analysis Pipeline
================================================
Analyzes the Pima Indians Diabetes dataset to explore the relationship
between patient vitals and diabetes outcomes.

Dataset source: National Institute of Diabetes and Digestive and Kidney Diseases
Available at: https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database

Usage:
    apptainer run --bind $(pwd):/app --pwd /app biomed-viz.sif analyze.py
"""

import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for headless environments
import matplotlib.pyplot as plt

DATA_PATH = "./data/diabetes.csv"
OUTPUT_PLOT = "./output/bmi_vs_bp_plot.png"
OUTPUT_PLOT2 = "./output/age_vs_glucose_plot.png"
OUTPUT_STATS = "./output/summary_stats.txt"


def main():
    # Load the dataset
    print(f"Loading dataset from {DATA_PATH}...")
    try:
        df = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: Could not find {DATA_PATH}")
        print("Check that the data file exists and your bind mount is correct.")
        print("See data/README.md for download instructions.")
        return

    print(f"Loaded {len(df)} records with {len(df.columns)} variables.")

    # Generate summary statistics for clinical variables
    print("Generating summary statistics...")
    clinical_vars = ["BMI", "BloodPressure", "Age", "Glucose"]
    stats = df[clinical_vars].describe()

    with open(OUTPUT_STATS, "w") as f:
        f.write("Pima Indians Diabetes Dataset — Summary Statistics\n")
        f.write("=" * 52 + "\n\n")
        f.write(f"Total records: {len(df)}\n")
        f.write(f"Diabetes positive (Outcome=1): {df['Outcome'].sum()}\n")
        f.write(f"Diabetes negative (Outcome=0): {(df['Outcome'] == 0).sum()}\n\n")
        f.write("Clinical Variables:\n")
        f.write("-" * 52 + "\n")
        f.write(stats.to_string())
        f.write("\n")

    print(f"Summary statistics saved to {OUTPUT_STATS}")

    # Clean data: filter out rows where BMI or BloodPressure is 0
    # (0 represents missing data in this dataset)
    df_clean = df[(df["BMI"] > 0) & (df["BloodPressure"] > 0)].copy()
    print(f"After filtering missing values: {len(df_clean)} records.")

    # Generate visualization
    print("Generating scatter plot...")
    plt.figure(figsize=(8, 6))
    sns.scatterplot(
        data=df_clean,
        x="BMI",
        y="BloodPressure",
        hue="Outcome",
        palette="Set1",
        alpha=0.7,
    )
    plt.title("Patient BMI vs. Diastolic Blood Pressure")
    plt.xlabel("Body Mass Index (BMI)")
    plt.ylabel("Diastolic Blood Pressure (mm Hg)")
    plt.legend(title="Diabetes Outcome", labels=["Negative (0)", "Positive (1)"])
    plt.tight_layout()
    plt.savefig(OUTPUT_PLOT, dpi=300)
    print(f"Plot saved to {OUTPUT_PLOT}")

    # Exercise: uncomment the block below to generate a second plot (Age vs. Glucose)
    # print("Generating Age vs. Glucose scatter plot...")
    # df_clean2 = df[(df["Glucose"] > 0)].copy()
    # plt.figure(figsize=(8, 6))
    # sns.scatterplot(
    #     data=df_clean2,
    #     x="Age",
    #     y="Glucose",
    #     hue="Outcome",
    #     palette="Set1",
    #     alpha=0.7,
    # )
    # plt.title("Patient Age vs. Plasma Glucose Concentration")
    # plt.xlabel("Age (years)")
    # plt.ylabel("Plasma Glucose (mg/dL)")
    # plt.legend(title="Diabetes Outcome", labels=["Negative (0)", "Positive (1)"])
    # plt.tight_layout()
    # plt.savefig(OUTPUT_PLOT2, dpi=300)
    # print(f"Plot saved to {OUTPUT_PLOT2}")

    print("\nPipeline complete. Check the ./output/ directory for results.")


if __name__ == "__main__":
    main()
