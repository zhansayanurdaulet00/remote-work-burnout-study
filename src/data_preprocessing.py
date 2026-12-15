
from pathlib import Path
import pandas as pd


def load_dataset(file_path):
    """
    Load the remote work burnout dataset.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    if file_path.suffix.lower() == ".csv":
        df = pd.read_csv(file_path)
    elif file_path.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)
    else:
        raise ValueError(
            "Unsupported file format. Use CSV or Excel."
        )

    return df


def inspect_dataset(df):
    """
    Check dataset dimensions, columns and missing values.
    """
    print("Dataset shape:", df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

    return df


def prepare_dataset(df):
    """
    Prepare a copy of the dataset for further analysis.
    """
    df = df.copy()

    df.columns = (
        df.columns.astype(str).str.strip()
    )

    return df


def main():
    data_path = Path("data/sample/burnout_remote_work.csv")

    df = load_dataset(data_path)
    df = prepare_dataset(df)
    df = inspect_dataset(df)

    print("\nData preprocessing inspection completed.")


if __name__ == "__main__":
    main()
