import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TRAIN_FILE = os.path.join(
    BASE_DIR,
    "datasets",
    "banking77",
    "train.csv"
)

MODEL_FILE = os.path.join(
    os.path.dirname(__file__),
    "intent_model.pkl"
)


def train_model():

    import pandas as pd

    df = pd.read_csv(TRAIN_FILE)

    X = df["text"]
    y = df["category"]

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2),
                max_features=20000
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000
            )
        )
    ])

    model.fit(X, y)

    joblib.dump(model, MODEL_FILE)

    print("Intent model trained successfully.")
    print(f"Model saved at: {MODEL_FILE}")


def predict_intent(text):

    if not os.path.exists(MODEL_FILE):
        raise FileNotFoundError(
            "Intent model not found. Train the model first."
        )

    model = joblib.load(MODEL_FILE)

    return model.predict([text])[0]


if __name__ == "__main__":
    train_model()