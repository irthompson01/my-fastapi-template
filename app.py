import os

import uvicorn
from dotenv import load_dotenv

load_dotenv("src/.env")

# Retrieve the logging level from the environment variable
env_log_level = os.getenv("LOG_LEVEL", "info").lower()

if __name__ == "__main__":
    cert_file = os.environ["SSL_CERT"]
    key_file = os.environ["SSL_KEY"]
    port = int(os.environ["PORT"])
    uvicorn.run(
        "src.main:app",
        port=port,
        host="0.0.0.0",
        ssl_certfile=cert_file,
        ssl_keyfile=key_file,
        log_level=env_log_level,
    )
