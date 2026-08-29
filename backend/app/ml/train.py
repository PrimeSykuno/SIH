from pathlib import Path

import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from xgboost import XGBClassifier


BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(
    exist_ok=True
)

DATA_FILE = DATA_DIR / "training_data.csv"

MODEL_FILE = (
    Path(__file__).resolve().parent /
    "landslide_model.pkl"
)


FEATURES = [
    "rainfall_1h",
    "rainfall_24h",
    "rainfall_7d",
    "soil_moisture",
    "slope",
    "elevation",
    "historical_events",
    "ndvi_change"
]


def generate_dataset(
    samples=10000
):

    rng = np.random.default_rng(42)

    rainfall_1h = rng.uniform(
        0,
        80,
        samples
    )

    rainfall_24h = rng.uniform(
        0,
        300,
        samples
    )

    rainfall_7d = rng.uniform(
        0,
        800,
        samples
    )

    soil_moisture = rng.uniform(
        0.1,
        0.95,
        samples
    )

    slope = rng.uniform(
        0,
        60,
        samples
    )

    elevation = rng.uniform(
        100,
        3000,
        samples
    )

    historical_events = rng.poisson(
        1.5,
        samples
    )

    ndvi_change = rng.uniform(
        -0.8,
        0.3,
        samples
    )

    risk = (
        rainfall_1h * 0.018
        + rainfall_24h * 0.006
        + rainfall_7d * 0.0015
        + soil_moisture * 2.2
        + slope * 0.035
        + historical_events * 0.12
        - ndvi_change * 0.15
    )

    probability = 1 / (
        1 + np.exp(-(
            risk - 3.4
        ))
    )

    landslide = (
        rng.random(samples)
        < probability
    ).astype(int)

    df = pd.DataFrame({
        "rainfall_1h": rainfall_1h,
        "rainfall_24h": rainfall_24h,
        "rainfall_7d": rainfall_7d,
        "soil_moisture": soil_moisture,
        "slope": slope,
        "elevation": elevation,
        "historical_events": historical_events,
        "ndvi_change": ndvi_change,
        "landslide": landslide
    })

    df.to_csv(
        DATA_FILE,
        index=False
    )

    return df


def train():

    if DATA_FILE.exists():

        df = pd.read_csv(
            DATA_FILE
        )

    else:

        df = generate_dataset()

    X = df[FEATURES]

    y = df["landslide"]

    X_train, X_test, y_train, y_test = (
        train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y
        )
    )

    model = XGBClassifier(
        n_estimators=250,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        random_state=42
    )

    model.fit(
        X_train,
        y_train
    )

    predictions = model.predict(
        X_test
    )

    print(
        classification_report(
            y_test,
            predictions
        )
    )

    joblib.dump(
        model,
        MODEL_FILE
    )

    print(
        f"Model saved to: {MODEL_FILE}"
    )


if __name__ == "__main__":
    train()
