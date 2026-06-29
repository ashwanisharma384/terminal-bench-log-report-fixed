FROM python:3.11.8-slim-bookworm@sha256:d2948de498f39fc11e4bf1bc60bf9746e5008d6be6f2d57053e1f57930198083

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
