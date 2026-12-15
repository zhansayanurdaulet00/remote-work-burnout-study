
import pandas as pd
from scipy.stats import spearmanr, kruskal


def descriptive_statistics(df, columns):
    """Calculate descriptive statistics."""
    return df[columns].describe().T


def spearman_correlation(df, columns):
    """Calculate Spearman correlation matrix."""
    return df[columns].corr(method="spearman")


def reliability_analysis(df, item_columns):
    """Calculate Cronbach's alpha."""
    items = df[item_columns].dropna()
    k = items.shape[1]

    if k < 2:
        raise ValueError("At least two items are required.")

    item_variances = items.var(axis=0, ddof=1)
    total_variance = items.sum(axis=1).var(ddof=1)

    if total_variance == 0:
        return float("nan")

    alpha = (k / (k - 1)) * (
        1 - item_variances.sum() / total_variance
    )

    return alpha


def kruskal_test(df, group_column, outcome_column):
    """Compare independent work-format groups."""
    groups = [
        group[outcome_column].dropna()
        for _, group in df.groupby(group_column)
    ]

    if len(groups) < 2 or any(len(g) == 0 for g in groups):
        raise ValueError("At least two non-empty groups are required.")

    return kruskal(*groups)


if __name__ == "__main__":
    print("Statistical analysis functions are ready.")
    print("Use the functions with verified dataset columns.")
