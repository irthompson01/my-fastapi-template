import os

from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env.


class Config:
    SSL_CERT = os.getenv("SSL_CERT")
    SSL_KEY = os.getenv("SSL_KEY")
    SSL_VERIFY = False if os.getenv("SSL_VERIFY") != "True" else True
    PORT = os.getenv("PORT")
    LOG_LEVEL = os.getenv("LOG_LEVEL")
    APP_NAME = os.getenv("APP_NAME")
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    CORS_ORIGINS = (
        os.getenv("CORS_ORIGINS", "").split(",") if os.getenv("CORS_ORIGINS") else "*"
    )
