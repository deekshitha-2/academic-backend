import pytest
from app.main import create_app


@pytest.fixture
def client():
    """Create test client"""
    app = create_app()
    from fastapi.testclient import TestClient
    return TestClient(app)
