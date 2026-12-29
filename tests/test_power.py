"""API tests for POST /power."""

import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 10, 1024), (2, -1, 0.5), (0, 0, 1)],
)
def test_power_returns_result(client: TestClient, a: float, b: float, expected: float) -> None:
    """A valid request returns a raised to the power of b."""
    response = client.post("/power", json={"a": a, "b": b})

    assert response.status_code == 200
    assert response.json() == {"result": expected}


@pytest.mark.parametrize(
    ("a", "b"),
    [(0, -1), (-8, 1 / 3), (10, 1000)],
    ids=["zero-to-negative", "negative-to-fraction", "too-large"],
)
def test_power_rejects_undefined_or_too_large(client: TestClient, a: float, b: float) -> None:
    """An undefined or overflowing result is answered with HTTP 400."""
    response = client.post("/power", json={"a": a, "b": b})

    assert response.status_code == 400
    assert "detail" in response.json()


def test_power_requires_both_operands(client: TestClient) -> None:
    """A request without b is answered with HTTP 422."""
    response = client.post("/power", json={"a": 2})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "b"]
