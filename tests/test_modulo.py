"""API tests for POST /modulo."""

import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(7, 3, 1), (-7, 3, 2), (7, -3, -2), (5.5, 2, 1.5)],
)
def test_modulo_returns_remainder(client: TestClient, a: float, b: float, expected: float) -> None:
    """A valid request returns the remainder, which takes the sign of b."""
    response = client.post("/modulo", json={"a": a, "b": b})

    assert response.status_code == 200
    assert response.json() == {"result": expected}


def test_modulo_rejects_zero_divisor(client: TestClient) -> None:
    """A zero b is answered with HTTP 400."""
    response = client.post("/modulo", json={"a": 7, "b": 0})

    assert response.status_code == 400
    assert "detail" in response.json()


def test_modulo_rejects_non_numeric_operand(client: TestClient) -> None:
    """A non-numeric b is answered with HTTP 422."""
    response = client.post("/modulo", json={"a": 7, "b": "three"})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "b"]
