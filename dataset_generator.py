"""Extract analyzer features from every .py file in dataset_codes/."""
from pathlib import Path
import pandas as pd
from analyzer import analyze_file

FOLDER = Path("dataset_codes")
OUTPUT = "code_complexity_dataset.csv"

if __name__ == "__main__":
    records = []
    for path in sorted(FOLDER.glob("*.py")):
        try:
            row = analyze_file(path)
            row["filename"] = path.name
            records.append(row)
        except (SyntaxError, UnicodeError, OSError) as exc:
            print(f"Skipped {path.name}: {exc}")
    if not records:
        raise SystemExit("No valid Python files found in dataset_codes/")
    df = pd.DataFrame(records)
    df = df[["filename", "functions", "classes", "if_statements", "loops", "loc",
             "comment_lines", "comment_ratio", "cyclomatic_complexity", "max_nesting_depth"]]
    df.to_csv(OUTPUT, index=False)
    print(f"Saved {OUTPUT} | shape={df.shape}")
