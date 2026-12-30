from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest
import time

app = FastAPI(title="E-Commerce Reliability Platform")

# Prometheus metrics
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of application requests",
    ["endpoint", "method", "status"]
)

REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds",
    "Application request latency"
)

ERROR_COUNT = Counter(
    "app_errors_total",
    "Total application errors"
)

@app.get("/")
def home():
    REQUEST_COUNT.labels("/", "GET", "200").inc()
    return {"message": "E-Commerce API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/ready")
def ready():
    return {"status": "ready"}

@app.get("/products")
def products():
    start = time.time()

    with REQUEST_LATENCY.time():
        time.sleep(0.2)

    REQUEST_COUNT.labels("/products", "GET", "200").inc()

    return {
        "products": [
            {"id": 1, "name": "Laptop", "price": 55000},
            {"id": 2, "name": "Mobile", "price": 20000},
            {"id": 3, "name": "Headphones", "price": 2000}
        ],
        "response_time": round(time.time() - start, 3)
    }

@app.get("/simulate-error")
def simulate_error():
    ERROR_COUNT.inc()
    REQUEST_COUNT.labels(
        "/simulate-error", "GET", "500"
    ).inc()

    return Response(
        content='{"error": "Simulated server failure"}',
        status_code=500,
        media_type="application/json"
    )

@app.get("/simulate-slow")
def simulate_slow():
    with REQUEST_LATENCY.time():
        time.sleep(5)

    return {"message": "Slow response completed"}

@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type="text/plain"
    )