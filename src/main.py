
import os
import yaml
import pandas as pd


def main():

    # 1. Load configuration
    with open("config.yaml", "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    input_path = config["data"]["input_path"]
    log_path = config["data"]["output_log_path"]

    variables = config["variables"]

    # 2. Check input file
    if not os.path.exists(input_path):
        raise FileNotFoundError(
            f"Dataset not found: {input_path}"
        )

    # 3. Load real survey dataset
    df = pd.read_csv(input_path)

    if df.empty:
        raise ValueError("The dataset is empty.")

    # 4. Define required columns
    required_columns = (
        variables["independent"]
        + [variables["dependent"]]
        + variables["additional_predictors"]
        + [variables["group_variable"]]
        + variables["controls"]
    )

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing dataset columns: {missing_columns}"
        )

    # 5. Check data quality
    missing_values = df[required_columns].isna().sum()

    # 6. Separate numeric and categorical variables
    numeric_columns = (
        variables["independent"]
        + [variables["dependent"]]
        + variables["additional_predictors"]
    )

    numeric_data = df[numeric_columns].apply(
        pd.to_numeric, errors="coerce"
    )

    categorical_columns = (
        [variables["group_variable"]]
        + variables["controls"]
    )

    # 7. Descriptive statistics
    numeric_summary = numeric_data.describe().round(3)

    categorical_summary = {
        col: df[col].value_counts(dropna=False)
        for col in categorical_columns
    }

    # 8. Create output directory
    os.makedirs(
        os.path.dirname(log_path),
        exist_ok=True
    )

    # 9. Save results
    with open(log_path, "w", encoding="utf-8") as log_file:

        log_file.write(
            "=== REMOTE WORK AND BURNOUT RESEARCH ===\n\n"
        )

        log_file.write(
            "=== DATASET INFORMATION ===\n"
        )

        log_file.write(f"Observations: {len(df)}\n")
        log_file.write(f"Variables: {len(df.columns)}\n\n")

        log_file.write(
            "=== MISSING VALUES ===\n"
        )

        log_file.write(
            missing_values.to_string()
        )

        log_file.write("\n\n=== NUMERIC DESCRIPTIVE STATISTICS ===\n")

        log_file.write(
            numeric_summary.to_string()
        )

        log_file.write(
            "\n\n=== CATEGORICAL VARIABLE DISTRIBUTIONS ===\n"
        )

        for column, counts in categorical_summary.items():

            log_file.write(f"\n{column}:\n")
            log_file.write(counts.to_string())
            log_file.write("\n")

        log_file.write(
            "\n=== PIPELINE EXECUTION STATUS: SUCCESS ===\n"
        )

    # 10. Display results
    print("Research pipeline completed successfully!")
    print(f"Observations: {len(df)}")
    print(f"Variables: {len(df.columns)}")
    print(f"Missing values: {missing_values.sum()}")
    print(f"Results saved to: {log_path}")


if __name__ == "__main__":
    main()
