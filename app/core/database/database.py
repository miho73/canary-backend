from functools import reduce

import redis
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.core.config import get

SQLALCHEMY_DATABASE_URL = "postgresql://{user}:{password}@{host}:{port}/{dbname}".format(
  host=get("database.relational.host"),
  port=get("database.relational.port"),
  password=get("database.relational.password"),
  user=get("database.relational.user"),
  dbname=get("database.relational.name")
)

engine = create_engine(
  SQLALCHEMY_DATABASE_URL,
  echo=get("database.relational.echo")
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

BaseTable = declarative_base()


def create_connection():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()


from sqlalchemy.types import TypeDecorator, String


class EnumAsValue(TypeDecorator):
  impl = String

  def __init__(self, enumtype, *args, **kwargs):
    self._enumtype = enumtype
    super().__init__(*args, **kwargs)

  def process_bind_param(self, value, dialect):
    return value.value if value is not None else None

  def process_result_value(self, value, dialect):
    return self._enumtype(value) if value is not None else None


def jsonb_path_equals(column, path_string, target_value):
  path_keys = path_string.split(".")
  path_expression = reduce(lambda obj, key: obj[key], path_keys, column)

  return path_expression.astext == str(target_value)


redis_db0 = redis.Redis(
  host=get("database.redis.host"),
  port=get("database.redis.port"),
  password=get("database.redis.password"),
  db=0,
  decode_responses=True
)
