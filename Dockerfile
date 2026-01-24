# syntax=docker/dockerfile:1
FROM python:3-slim-bullseye
RUN apt-get update && apt-get install -y curl

HEALTHCHECK --interval=5m --timeout=30s CMD curl -kf https://localhost:8000/docs || exit 1

RUN groupadd -r rdf-lpgx && groupadd -g 947 947 && useradd --no-log-init -r -g rdf-lpgx rdf-lpgx && usermod -G947 rdf-lpgx

WORKDIR /app

COPY ./requirements.txt ./requirements.txt
RUN pip3 install --no-cache-dir -r requirements.txt

COPY ./src ./src
COPY ./main.py ./main.py

RUN mkdir -p ./src/logs/rdf-lpgx && chown -R rdf-lpgx:rdf-lpgx /app

USER rdf-lpgx

CMD ["python", "main.py"]
