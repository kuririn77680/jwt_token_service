from fastapi import FastAPI
from .database.core import engine, Base
from .entities.user import User
from .api import register_routes
from .logging import configure_logging, LogLevels


configure_logging(LogLevels.info)

app = FastAPI()

register_routes(app)