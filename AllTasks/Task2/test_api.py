import requests
import pytest
import time
from schema import PostSchema, CommentSchema, UserSchema

BASE_URL = "https://jsonplaceholder.typicode.com"

endpoints = [
    ("/posts", PostSchema),
    ("/comments", CommentSchema),
    ("/users", UserSchema),
]

# Parameterized test for multiple endpoints
@pytest.mark.parametrize("endpoint, schema", endpoints)
def test_api_endpoints(endpoint, schema):
    start_time = time.time()
    
    response = requests.get(BASE_URL + endpoint)
    
    end_time = time.time()
    response_time = end_time - start_time

    # Status code validation
    assert response.status_code == 200

    # Response time validation
    assert response_time < 2, f"Response time is too high: {response_time}"

    # Schema validation
    data = response.json()
    for item in data[:5]:  # validate first 5 records
        schema(**item)