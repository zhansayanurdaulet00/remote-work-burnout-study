
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns


def create_correlation_heatmap(df, columns, output_path):
    """Create Spearman correlation heatmap."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    corr = df[columns].corr(method="spearman")

    plt.figure(figsize=(10, 8))
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="vlag",
        center=0,
        square=True
    )

    plt.title("Spearman Correlation Matrix")
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()


def create_exhaustion_boxplot(
    df, group_column, exhaustion_column, output_path
):
    """Compare exhaustion across work formats."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(9, 6))
    sns.boxplot(
        data=df,
        x=group_column,
        y=exhaustion_column
    )

    plt.title("Exhaustion Scores Across Work Formats")
    plt.xlabel("Work Format")
    plt.ylabel("Exhaustion Score")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    print("Visualization functions are ready.")
