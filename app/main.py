from fastapi import FastAPI, Request
from prometheus_client import Counter, make_asgi_app
from starlette.middleware.base import BaseHTTPMiddleware

# Initialize FastAPI application
app = FastAPI(
    title="OpsPilot AI",
    description="Intelligent Cloud Operations Platform",
    version="1.0.0"
)

# Prometheus request counter
REQUEST_COUNT = Counter(
    "opspilot_http_requests_total",
    "Total HTTP requests",
    ["method", "path", "status_code"]
)


# Middleware to count HTTP requests
class MetricsMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        response = await call_next(request)

        if request.url.path != "/metrics":
            REQUEST_COUNT.labels(
                method=request.method,
                path=request.url.path,
                status_code=str(response.status_code)
            ).inc()

        return response


# Register middleware
app.add_middleware(MetricsMiddleware)

# Prometheus metrics endpoint
app.mount("/metrics", make_asgi_app())


# Home endpoint
@app.get("/")
def home():
    return {
        "application": "OpsPilot AI",
        "message": "Cloud Operations Platform is running",
        "status": "success"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"

    }