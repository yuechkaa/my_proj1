import json
import os
import random
import time
import sys
from urllib.request import Request, urlopen

URL = os.environ.get('PREDICTION_URL', 'http://localhost:8000/api/prediction')
# Synthetic examples for testing the service, not training data.
CARS = [
    ('ritz', 2014, 5.59, 27000, 'Petrol', 'Dealer', 'Manual'),
    ('swift', 2016, 6.5, 35000, 'Petrol', 'Dealer', 'Manual'),
    ('city', 2015, 12.0, 42000, 'Diesel', 'Dealer', 'Automatic'),
    ('fortuner', 2017, 30.0, 45000, 'Diesel', 'Dealer', 'Automatic'),
    ('alto', 2012, 3.0, 60000, 'Petrol', 'Individual', 'Manual'),
]
item_id = 1
while True:
    name, year, price, mileage, fuel, seller, transmission = random.choice(CARS)
    features = dict(Year=year, Present_Price=round(price * random.uniform(0.9, 1.1), 2),
                    Driven_kms=int(mileage * random.uniform(0.8, 1.2)), Owner=random.choice([0, 0, 1]),
                    Car_Name=name, Fuel_Type=fuel, Selling_type=seller, Transmission=transmission)
    request = Request(f'{URL}?item_id={item_id}', data=json.dumps(features).encode(),
                      headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urlopen(request, timeout=10) as response:
            print(response.status, response.read().decode(), flush=True)
    except Exception as error:
        print('Request error:', error, flush=True)
        if '--once' in sys.argv:
            raise
    if '--once' in sys.argv:
        break
    item_id += 1
    time.sleep(random.uniform(0, 5))
