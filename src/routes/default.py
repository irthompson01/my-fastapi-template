"""
Default Endoints for Vocabulary API
"""

import sys
from datetime import datetime, timezone

sys.path.append("..")

from fastapi import APIRouter, Request, Response
from fastapi.templating import Jinja2Templates

from src.config import Config
from src.utils.logging import get_logger

# Define logger and SSL Veryify
logger = get_logger(__name__)
SSL_VERIFY = Config.SSL_VERIFY

# Define the router
default_router = APIRouter()
templates = Jinja2Templates(directory="src/templates")


@default_router.get("/")
async def root(request: Request, response: Response):
    stats = [
        {"label": "Requests (24h)", "value": "12,480", "delta": "+4.2%"},
        {"label": "Error Rate", "value": "0.18%", "delta": "-0.04%"},
        {"label": "Avg Latency", "value": "142 ms", "delta": "-6 ms"},
        {"label": "Cache Hit Rate", "value": "91.3%", "delta": "+1.1%"},
    ]
    tags = ["FastAPI", "Jinja2", "Template Demo", "Observability Ready"]
    activity = [
        {
            "timestamp": "09:12:04",
            "route": "/api/health",
            "state": "success",
            "label": "Healthy",
            "latency_ms": 12,
        },
        {
            "timestamp": "09:11:37",
            "route": "/api/hello",
            "state": "success",
            "label": "OK",
            "latency_ms": 48,
        },
        {
            "timestamp": "09:10:59",
            "route": "/api/extract",
            "state": "warning",
            "label": "Slow",
            "latency_ms": 402,
        },
        {
            "timestamp": "09:10:32",
            "route": "/api/unknown",
            "state": "danger",
            "label": "404",
            "latency_ms": 3,
        },
    ]
    context = {
        "request": request,
        "app_name": Config.APP_NAME,
        "overview": (
            "This template demonstrates how to pass structured data into a "
            "Jinja2 view. Swap the content with real metrics, traces, or "
            "business data."
        ),
        "stats": stats,
        "tags": tags,
        "activity": activity,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "environment": Config.ENVIRONMENT,
    }
    return templates.TemplateResponse("template.html", context)


@default_router.get("/api/hello")
async def hello_world(request: Request, response: Response):
    return {"message": "Hello World!"}


@default_router.get("/api/health")
async def health(request: Request, response: Response):
    return {"message": "OK"}
