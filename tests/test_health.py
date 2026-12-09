import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.main import create_app


def test_health_reports_build_version(monkeypatch):
    monkeypatch.setenv("BUILD_VERSION", "abc123")
    response = TestClient(create_app()).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "abc123"}


@pytest.mark.parametrize("value", [None, ""])
def test_missing_build_version_fails_at_startup(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("BUILD_VERSION", raising=False)
    else:
        monkeypatch.setenv("BUILD_VERSION", value)
    with pytest.raises(ValidationError):
        create_app()
