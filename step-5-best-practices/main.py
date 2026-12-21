import os
import socket

from fastapi import FastAPI

app = FastAPI(title="Docker Demo API")


@app.get("/")
def root():
    return {
        "message": "Hello from inside a container!",
        # Inside a container, the hostname is the container ID
        "hostname": socket.gethostname(),
        "version": os.getenv("APP_VERSION", "1.0"),
    }


@app.get("/health")
def health():
    return {"status": "ok"}
