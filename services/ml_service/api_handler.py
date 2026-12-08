import pickle
import pandas as pd
from pathlib import Path


class FastAPIHandler:
    def __init__(self):
        path = Path("/models/model.pkl")

        if not path.exists():
            path = Path(__file__).resolve().parent.parent / "models/model.pkl"

        with open(path, "rb") as file:
            self.model = pickle.load(file)

    def predict(self, features):
        data = pd.DataFrame([features])
        return float(self.model.predict(data)[0])
