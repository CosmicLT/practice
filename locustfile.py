from locust import HttpUser, task, between
import random

class MLModelUser(HttpUser):
    wait_time = between(0.5, 2.5)

    @task(1)
    def test_hotel(self):
        payload = {
            "num_guests": random.randint(1, 4),
            "booking_length": random.randint(1, 30),
            "season": random.choice(["summer", "winter"]),
        }
        self.client.post("/predict/hotel", json=payload)

    @task(3)  # 3x more frequent
    def test_car(self):
        payload = {
            "mileage": random.randint(5000, 100000),
            "age": random.randint(1, 10),
            "engine_size": random.uniform(1.0, 3.0),
        }
        self.client.post("/predict/car", json=payload)