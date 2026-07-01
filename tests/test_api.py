import pytest
import json
import sys
sys.path.insert(0, '../backend')

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health(client):
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json['status'] == 'healthy'

def test_chat(client):
    response = client.post('/api/chat', json={'message': 'hello'})
    assert response.status_code == 200
    assert 'response' in response.json

def test_classify(client):
    response = client.post('/api/classify', json={'text': 'this is a test'})
    assert response.status_code == 200
    assert 'classification' in response.json

def test_predict(client):
    response = client.post('/api/predict', json={'data': [1, 2, 3]})
    assert response.status_code == 200
    assert 'prediction' in response.json