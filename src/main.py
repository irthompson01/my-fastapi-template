import sys

sys.path.append("..")

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
from fastapi.staticfiles import StaticFiles

from src.config import Config
from src.routes.default import default_router
from src.utils.logging import get_logger

# Define logger
logger = get_logger(__name__)

# Define the FastAPI app
app = FastAPI(
    title=f"{Config.APP_NAME}",
    description=f"{Config.APP_NAME} is a template for a FastAPI application.",
    version="0.1.0",
)

# Define the middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=Config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(HTTPSRedirectMiddleware)

# Serve generated test report (if present)
app.mount(
    "/test-report",
    StaticFiles(directory="test-report", html=True),
    name="test-report",
)


@app.middleware("http")
async def log_request_headers(request: Request, call_next):
    # Log the request method and URL
    method = request.method
    url = request.url.path
    logger.info(f"Request: {method} {url}")

    # Log all headers
    headers = dict(request.headers)
    logger.info(f"Request headers: {headers}")

    # Proceed to the next middleware or route handler
    response = await call_next(request)

    return response


# Define the routes
app.include_router(default_router)
