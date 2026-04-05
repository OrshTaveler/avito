import pytest

from api_client import ApiClient
from data_generator import generate_item, generate_seller_id

BASE_URL = "https://qa-internship.avito.com"


@pytest.fixture(scope="session")
def client():
    return ApiClient(BASE_URL)


@pytest.fixture
def item_payload():
    return generate_item()


@pytest.fixture
def seller_id():
    return generate_seller_id()


@pytest.fixture
def created_item(client, item_payload):
    response = client.create_item(item_payload)
    assert response.status_code == 200

    data = response.json()
    return data
