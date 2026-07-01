import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_status_online(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'online'

def test_index_has_server_name(client):
    response = client.get('/')
    data = response.get_json()
    assert 'server' in data

def test_index_has_timestamp(client):
    response = client.get('/')
    data = response.get_json()
    assert 'timestamp' in data
