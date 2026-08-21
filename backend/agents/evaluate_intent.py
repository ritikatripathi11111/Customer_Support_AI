import os
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report
from agents.intent_classifier import predict_intent


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

TEST_FILE = os.path.join(
    BASE_DIR,
    "datasets",
    "banking77",
    "test.csv"
)


def evaluate_model():

    df = pd.read_csv(TEST_FILE)

    texts = df["text"].tolist()
    actual = df["category"].tolist()

    predicted = []

    for text in texts:
        predicted.append(predict_intent(text))

    accuracy = accuracy_score(actual, predicted)

    print("\n===================================")
    print("BANKING77 INTENT MODEL EVALUATION")
    print("===================================")

    print(f"\nTest samples: {len(df)}")
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Accuracy percentage: {accuracy * 100:.2f}%")

    print("\nClassification Report:")
    print(
        classification_report(
            actual,
            predicted,
            zero_division=0
        )
    )


if __name__ == "__main__":
    evaluate_model()