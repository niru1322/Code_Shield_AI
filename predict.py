"""Command-line prediction for a Python file."""
import argparse
import joblib
import pandas as pd
from analyzer import analyze_file, FEATURES

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ColdShield AI code complexity predictor")
    parser.add_argument("file", help="Path to a .py file")
    args = parser.parse_args()
    metrics = analyze_file(args.file)
    model = joblib.load("complexity_model.pkl")
    encoder = joblib.load("complexity_label_encoder.pkl")
    prediction = encoder.inverse_transform(model.predict(pd.DataFrame([metrics], columns=FEATURES)))[0]
    print("\n========== COLDSHIELD AI ==========")
    print("CODE COMPLEXITY ANALYZER")
    print("File:", args.file)
    print("----------------------------------")
    for key, value in metrics.items():
        label = key.replace("_", " ").title()
        print(f"{label:<26}: {value}{'%' if key == 'comment_ratio' else ''}")
    print("----------------------------------")
    print("COMPLEXITY LEVEL:", prediction)
    print("==================================")
