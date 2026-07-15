# Pinned by digest for reproducibility (python:3.13-slim, multi-arch index digest).
FROM python:3.13-slim@sha256:b04b5d7233d2ad9c379e22ea8927cd1378cd15c60d4ef876c065b25ea8fb3bf3

# Test dependencies are baked in so the verifier can run offline (network_mode = "no-network").
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
