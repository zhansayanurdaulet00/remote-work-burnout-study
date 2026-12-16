
from pathlib import Path
import yaml
import pandas as pd

from data_preprocessing import (
    load_dataset,
    prepare_dataset,
    inspect_dataset
)

from statistical_analysis import (
    descriptive_statistics,
    spearman_correlation,
    kruskal_test
)

from visualization import (
    create_correlation_heatmap,
    create_exhaustion_boxplot
)


PROJECT_TITLE = (
    "The Impact of Remote Work Formats on Employee Emotional "
    "Burnout: Focusing on Boundary Blurring and Psychosocial Stressors"
)


def load_config(config_path="config.yaml"):
    """Load project configuration."""

    config_path = Path(config_path)

    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def main():

    print("=" * 75)
    print(PROJECT_TITLE)
    print("=" * 75)

    # 1. Load configuration
    config = load_config()

    # 2. Prepare output directories
    figures_dir = Path(config["output"]["figures"])
    outputs_dir = Path(config["output"]["tables"])

    figures_dir.mkdir(parents=True, exist_ok=True)
    outputs_dir.mkdir(parents=True, exist_ok=True)

    # 3. Load dataset
    data_path = Path(config["data"]["path"])

    df = load_dataset(data_path)
    df = prepare_dataset(df)

    print("\nDataset loaded successfully.")

    # 4. Inspect dataset
    inspect_dataset(df)

    expected_n = config["data"]["expected_observations"]

    print(f"\nExpected analytical sample: {expected_n}")
    print(f"Loaded observations: {len(df)}")

    # 5. Check research variables
    required_columns = [
        "Thuiswerk",
        "Werk_buitenwerktijd",
        "TP",
        "Socnorm",
        "AUT",
        "BK",
        "Uitputting"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Required research variables are missing: "
            f"{missing_columns}"
        )

    # 6. Descriptive statistics
    numeric_columns = [
        "Werk_buitenwerktijd",
        "TP",
        "Socnorm",
        "AUT",
        "BK",
        "Uitputting"
    ]

    descriptive = descriptive_statistics(
        df,
        numeric_columns
    )

    descriptive.to_csv(
        outputs_dir / "descriptive_statistics.csv"
    )

    print("\nDescriptive statistics saved.")

    # 7. Spearman correlation
    correlation = spearman_correlation(
        df,
        numeric_columns
    )

    correlation.to_csv(
        outputs_dir / "correlation_results.csv"
    )

    print("Spearman correlation results saved.")

    # 8. Kruskal-Wallis test
    kruskal_result = kruskal_test(
        df,
        "Thuiswerk",
        "Uitputting"
    )

    kruskal_table = pd.DataFrame([{
        "Test": "Kruskal-Wallis",
        "Statistic": kruskal_result.statistic,
        "p_value": kruskal_result.pvalue
    }])

    kruskal_table.to_csv(
        outputs_dir / "kruskal_results.csv",
        index=False
    )

    print("Kruskal-Wallis test results saved.")

    # 9. Correlation heatmap
    create_correlation_heatmap(
        df,
        numeric_columns,
        figures_dir / "correlation_heatmap.png"
    )

    # 10. Exhaustion by work format
    create_exhaustion_boxplot(
        df,
        "Thuiswerk",
        "Uitputting",
        figures_dir / "exhaustion_by_format.png"
    )

    # 11. Save dataset inspection information
    with open(
        outputs_dir / "dataset_summary.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(PROJECT_TITLE + "\n\n")
        file.write(f"Observations: {len(df)}\n")
        file.write(f"Variables: {len(df.columns)}\n")
        file.write(
            f"Missing values: {df.isna().sum().sum()}\n"
        )
        file.write(
            f"Duplicate rows: {df.duplicated().sum()}\n"
        )

    print("\n" + "=" * 75)
    print("RESEARCH PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 75)

    print(f"Figures saved in: {figures_dir}")
    print(f"Statistical outputs saved in: {outputs_dir}")


if __name__ == "__main__":
    main()
