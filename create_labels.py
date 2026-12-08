"""Create heuristic LOW/MEDIUM/HIGH labels from extracted metrics."""
import pandas as pd

INPUT = "code_complexity_dataset.csv"
OUTPUT = "complexity_training_dataset.csv"


def complexity_label(row):
    cc, depth, loc = int(row["cyclomatic_complexity"]), int(row["max_nesting_depth"]), int(row["loc"])
    if cc >= 11 or depth >= 5 or loc >= 301:
        return "HIGH"
    if cc >= 6 or depth >= 3 or loc >= 101:
        return "MEDIUM"
    return "LOW"

if __name__ == "__main__":
    df = pd.read_csv(INPUT)
    df["complexity_level"] = df.apply(complexity_label, axis=1)
    df.to_csv(OUTPUT, index=False)
    print("Complexity labels created:", OUTPUT)
    print(df["complexity_level"].value_counts())
    print("Dataset shape:", df.shape)
