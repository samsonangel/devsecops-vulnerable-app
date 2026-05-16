import pytest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))
from app.main import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/api/v1/health')
    assert response.status_code == 200

def test_process_data_missing_input_should_be_handled(client):
    # This triggers an unhandled KeyError in main.py, generating a 500 error instead of a 400.
    response = client.post('/api/v1/data', json={})
    assert response.status_code == 400  # Will fail because response is actually 500