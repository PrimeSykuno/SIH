from pathlib import Path

import joblib
import pandas as pd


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


class RiskPredictor:

    def __init__(self):

        if not MODEL_FILE.exists():

            raise FileNotFoundError(
                "ML model not found. "
                "Run: python -m app.ml.train"
            )

        self.model = joblib.load(
            MODEL_FILE
        )

    def predict(
        self,
        data: dict
    ):

        values = {
            feature: data.get(
                feature,
                0
            )
            for feature in FEATURES
        }

        X = pd.DataFrame(
            [values]
        )

        probability = float(
            self.model.predict_proba(
                X
            )[0][1]
        )

        score = round(
            probability * 100,
            2
        )

        level = self.get_level(
            score
        )

        factors = self.get_factors(
            data
        )

        return {
            "risk_score": score,
            "risk_level": level,
            "confidence": round(
                probability,
                3
            ),
            "factors": factors,
            "recommended_action":
                self.get_action(level)
        }

    @staticmethod
    def get_level(score):

        if score >= 80:
            return "CRITICAL"

        if score >= 60:
            return "VERY_HIGH"

        if score >= 40:
            return "HIGH"

        if score >= 20:
            return "MODERATE"

        return "LOW"

    @staticmethod
    def get_action(level):

        actions = {

            "CRITICAL":
                "Immediate field inspection and prepare evacuation.",

            "VERY_HIGH":
                "Deploy field teams and prepare emergency response.",

            "HIGH":
                "Increase monitoring and inspect vulnerable locations.",

            "MODERATE":
                "Continue monitoring weather and terrain conditions.",

            "LOW":
                "Routine monitoring."
        }

        return actions[level]

    @staticmethod
    def get_factors(data):

        factors = []

        if data.get(
            "rainfall_24h",
            0
        ) > 100:

            factors.append({
                "name": "24-hour rainfall",
                "impact": "HIGH"
            })

        if data.get(
            "slope",
            0
        ) > 30:

            factors.append({
                "name": "Terrain slope",
                "impact": "HIGH"
            })

        if data.get(
            "soil_moisture",
            0
        ) > 0.7:

            factors.append({
                "name": "Soil moisture",
                "impact": "HIGH"
            })

        if data.get(
            "historical_events",
            0
        ) >= 3:

            factors.append({
                "name": "Historical landslides",
                "impact": "HIGH"
            })

        if data.get(
            "ndvi_change",
            0
        ) < -0.2:

            factors.append({
                "name": "Vegetation change",
                "impact": "MEDIUM"
            })

        return factors
