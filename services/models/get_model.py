import mlflow
import mlflow.sklearn
import pickle
from pathlib import Path

mlflow.set_tracking_uri("http://localhost:5000")

run_id = "363668ff43144c9c83afb9c3cb979316"

client = mlflow.tracking.MlflowClient()
for artifact in client.list_artifacts(run_id):
    if artifact.is_dir:
        files = client.list_artifacts(run_id, artifact.path)
        if any(f.path.endswith("/MLmodel") for f in files):
            model_uri = f"runs:/{run_id}/{artifact.path}"
            break
else:
    raise RuntimeError("Model artifact not found")

model = mlflow.sklearn.load_model(model_uri)

path = Path(__file__).parent / "model.pkl"
with open(path, "wb") as file:
    pickle.dump(model, file)

print("Model saved:", path)
