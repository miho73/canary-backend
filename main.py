import logging
import os
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI

from app.core.config import mode
from app.core.logger import setup_logging

setup_logging()
log = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
  log.info("Environment: %s | Commit#: %s", mode, os.environ.get("commit"))
  log.info("Application started on %s", datetime.now().isoformat())
  # load_aaguid()
  yield
  log.info("Application ended on %s", datetime.now().isoformat())

app = FastAPI(lifespan=lifespan)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
