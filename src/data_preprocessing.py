
from pathlib import Path
import pandas as pd


def load_dataset(file_path):
    """
    Load the remote work burnout dataset.
    Supports CSV and Excel files.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    suffix = file_path.suffix.lower()

    if suffix == ".csv":
        df = pd.read_csv(file_path)

    elif suffix in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)

    else:
        raise ValueError(
            "Unsupported file format. Use CSV or Excel."
        )

    return df


def prepare_dataset(df):
    """
    Prepare a copy of the dataset.
    """
    df = df.copy()

    # Clean column names
    df.columns = (
        df.columns.astype(str).str.strip()
    )

    return df


def inspect_dataset(df):
    """
    Inspect dataset dimensions, columns,
    missing values and duplicate rows.
    """
    print("Dataset shape:", df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

    return df


if __name__ == "__main__":
    print(
        "Data preprocessing module is ready."
    )
