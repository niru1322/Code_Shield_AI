"""Train and save ColdShield AI's complexity classifier."""
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from analyzer import FEATURES

DATA = "complexity_training_dataset.csv"

if __name__ == "__main__":
    df = pd.read_csv(DATA)
    X, y = df[FEATURES], df["complexity_level"]
    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.20, random_state=42, stratify=y_encoded
    )
    model = RandomForestClassifier(n_estimators=200, random_state=42,
                                   class_weight="balanced")
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")
    print(classification_report(y_test, predictions,
                               target_names=encoder.classes_, zero_division=0))
    print("Confusion matrix:\n", confusion_matrix(y_test, predictions))
    print("Feature importance:\n", pd.DataFrame({
        "Feature": FEATURES, "Importance": model.feature_importances_
    }).sort_values("Importance", ascending=False).to_string(index=False))
    joblib.dump(model, "complexity_model.pkl")
    joblib.dump(encoder, "complexity_label_encoder.pkl")
    print("Saved complexity_model.pkl and complexity_label_encoder.pkl")
