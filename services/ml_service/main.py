import logging
from time import perf_counter
from fastapi import FastAPI, Request, Response, HTTPException
from pydantic import BaseModel
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from api_handler import FastAPIHandler

logger = logging.getLogger("uvicorn.error")
app = FastAPI()
handler = FastAPIHandler()
PREDICTIONS = Histogram('car_prediction_price', 'Predicted car price',
                        buckets=(0.5, 1, 2, 3, 5, 7.5, 10, 15, 20, 30, 40, 50))
REQUESTS = Counter('car_prediction_requests', 'Prediction HTTP requests', ['status'])
LATENCY = Histogram('car_prediction_duration_seconds', 'Prediction request duration')
for status in ('2xx', '4xx', '5xx'):
    REQUESTS.labels(status=status)


class CarFeatures(BaseModel):
    Year: int
    Present_Price: float
    Driven_kms: int
    Owner: int
    Car_Name: str
    Fuel_Type: str
    Selling_type: str
    Transmission: str


@app.middleware('http')
async def collect_metrics(request: Request, call_next):
    if request.url.path != '/api/prediction':
        return await call_next(request)
    start = perf_counter()
    status = 500
    try:
        response = await call_next(request)
        status = response.status_code
        return response
    finally:
        REQUESTS.labels(status=f'{status // 100}xx').inc()
        LATENCY.observe(perf_counter() - start)


@app.get('/')
def root():
    return {'Hello': 'World'}


@app.post('/api/prediction')
def prediction(item_id: int, features: CarFeatures, test_error: bool = False):
    if features.Driven_kms < 0 or features.Present_Price < 0:
        raise HTTPException(
            status_code=400,
            detail="Price and mileage must be non-negative"
        )

    try:
        if test_error:
            raise RuntimeError("Test internal error")

        result = handler.predict(features.model_dump())
        PREDICTIONS.observe(result)
        return {'item_id': item_id, 'predict': result}

    except Exception:
        logger.exception("Prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Internal prediction error"
        )


@app.get('/metrics', include_in_schema=False)
def metrics():
    return Response(content=generate_latest(), headers={'Content-Type': CONTENT_TYPE_LATEST})
