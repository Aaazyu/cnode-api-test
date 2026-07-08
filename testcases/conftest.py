import pytest
import yaml
import os
from common.api_client import ApiClient

config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "config.yaml")
with open(config_path) as f:
    config = yaml.safe_load(f)

@pytest.fixture(scope="session")
def api_client():
    return ApiClient(base_url=config["base_url"])

@pytest.fixture(scope="session")
def test_config():
    return config