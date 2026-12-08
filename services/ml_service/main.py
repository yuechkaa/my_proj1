from fastapi import FastAPI
from pydantic import BaseModel
from api_handler import FastAPIHandler

app = FastAPI()
handler = FastAPIHandler()


class CarFeatures(BaseModel):
    Year: int
    Present_Price: float
    Driven_kms: int
    Owner: int
    Car_Name: str
    Fuel_Type: str
    Selling_type: str
    Transmission: str


@app.get("/")
def root():
    return {"Hello": "World"}


@app.post("/api/prediction")
def prediction(item_id: int, features: CarFeatures):
    result = handler.predict(features.model_dump())
    return {"item_id": item_id, "predict": result}
