FROM python:3.11-slim
WORKDIR /requests
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY requests.py .
ENV PREDICTION_URL=http://ml_service:8000/api/prediction
CMD ["python", "-u", "requests.py"]
# docker build -t car_requests:1 .
# docker run --rm --network host -e PREDICTION_URL=http://localhost:8000/api/prediction car_requests:1
