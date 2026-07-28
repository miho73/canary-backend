from functools import lru_cache

import boto3
from botocore.client import BaseClient
from botocore.config import Config

from app.core.config import get
from app.core.exception.MissingConfigException import MissingConfigException


def _read_s3_config() -> dict:
  try:
    return get("database.s3")
  except KeyError as exc:
    raise MissingConfigException("database.s3.bucket_name and database.s3.region.") from exc


def _client_kwargs(s3_config: dict) -> dict:
  region = s3_config.get("region")
  if not region:
    raise MissingConfigException("database.s3.region.")

  return {
    "service_name": "s3",
    "region_name": region,
    "config": Config(
      signature_version="s3v4",
      s3={
        "addressing_style": "virtual",
      },
    ),
  }


@lru_cache
def get_s3_client() -> BaseClient:
  return boto3.client(**_client_kwargs(_read_s3_config()))


@lru_cache
def get_s3_resource():
  s3_config = _read_s3_config()
  kwargs = _client_kwargs(s3_config)
  kwargs.pop("service_name", None)

  return boto3.resource("s3", **kwargs)


class _LazyS3Client:
  def __getattr__(self, item):
    return getattr(get_s3_client(), item)


class _LazyS3Resource:
  def __getattr__(self, item):
    return getattr(get_s3_resource(), item)


client_s3 = _LazyS3Client()
resource_s3 = _LazyS3Resource()
