import os
import pytest
from dotenv import load_dotenv

load_dotenv()


@pytest.fixture(scope="session")
def base_url() -> str:

    value = os.environ.get("BASE_URL")

    if not value:
        pytest.fail("Set BASE_URL to the test application's URL" )

    return value.rstrip("/")