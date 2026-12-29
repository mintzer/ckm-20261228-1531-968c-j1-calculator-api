"""API tests for POST /sqrt."""

import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    ("a", "expected"),
    [(9, 3), (0, 0), (2, 1.41421356)],
)
def test_sqrt_returns_root(client: TestClient, a: float, expected: float) -> None:
    """A valid request returns the square root of a."""
    response = client.post("/sqrt", json={"a": a})

    assert response.status_code == 200
    assert response.json() == {"result": pytest.approx(expected)}


def test_sqrt_rejects_negative_operand(client: TestClient) -> None:
    """A negative a is answered with HTTP 400."""
    response = client.post("/sqrt", json={"a": -1})

    assert response.status_code == 400
    assert "detail" in response.json()


def test_sqrt_requires_operand(client: TestClient) -> None:
    """A request without a is answered with HTTP 422."""
    response = client.post("/sqrt", json={})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "a"]
