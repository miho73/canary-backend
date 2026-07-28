import os

import yaml

from app.core.exception.MissingConfigException import MissingConfigException

config = dict()

try:
  mode = os.environ["mode"]
except KeyError:
  raise EnvironmentError("Missing environmental variable: mode")

if mode == "dev":
  path = "config_dev.yml"
elif mode == "prod":
  path = "config_prod.yml"
else:
  raise EnvironmentError(f"Invalid mode: {mode}")

def get(key):
  keys = key.split(".")
  current = config
  for k in keys:
    if k in current:
      current = current[k]
    else:
      raise MissingConfigException(key)

  return current

with open(path, "r") as f:
  config.update(yaml.load(f, Loader=yaml.FullLoader))
  ENV = config["env"]
