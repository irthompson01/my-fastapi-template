# syntax=docker/dockerfile:1
FROM python:3-slim-bullseye
RUN apt-get update && apt-get install -y curl

HEALTHCHECK --interval=5m --timeout=30s CMD curl -kf https://localhost:8000/docs || exit 1

RUN groupadd -r template-api && groupadd -g 947 947 && useradd --no-log-init -r -g template-api template-api && usermod -G947 template-api

WORKDIR /app

COPY ./requirements.txt ./requirements.txt
RUN pip3 install --no-cache-dir -r requirements.txt

COPY ./src ./src
COPY ./main.py ./main.py

RUN mkdir -p ./src/logs/template-api && chown -R template-api:template-api /app

USER template-api

CMD ["python", "main.py"]
