"""Shared pytest fixtures for the API tests."""

import pytest
from fastapi.testclient import TestClient

from server import app


@pytest.fixture
def client() -> TestClient:
    """Return a test client for the app that does not run the startup hook.

    The client is deliberately not used as a context manager: entering it runs the
    startup hook, which creates calculator.db in the working directory.
    """
    return TestClient(app)
