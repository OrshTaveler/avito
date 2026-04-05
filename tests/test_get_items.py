import re

import allure


@allure.title("Get item by id: success")
def test_get_item_success(client, item_payload):
    create_response = client.create_item(item_payload)
    item_id = re.search(r"[0-9a-fA-F-]{36}", create_response.json()["status"]).group()

    response = client.get_item(item_id)

    assert response.status_code == 200

    data = response.json()[0]

    assert data["id"] == item_id
    assert data["name"] == item_payload["name"]
    assert data["price"] == item_payload["price"]
    assert data["sellerId"] == item_payload["sellerID"]


@allure.title("Get item by id: not found")
def test_get_item_not_found(client):
    invalid_id = "00000000-0000-0000-0000-000000000000"

    response = client.get_item(invalid_id)

    assert response.status_code == 404


@allure.title("Get item by id: invalid format")
def test_get_item_invalid_id_format(client):
    invalid_id = "invalid_id"

    response = client.get_item(invalid_id)

    assert response.status_code in (400, 404)


@allure.title("Get items by sellerId: success")
def test_get_items_by_seller_success(client, item_payload):
    seller_id = item_payload["sellerID"]

    ids = []
    for _ in range(2):
        response = client.create_item(item_payload)
        item_id = re.search(r"[0-9a-fA-F-]{36}", response.json()["status"]).group()
        ids.append(item_id)

    response = client.get_items_by_seller(seller_id)

    assert response.status_code == 200

    returned_ids = [item["id"] for item in response.json()]

    for item_id in ids:
        assert item_id in returned_ids


@allure.title("Get items by sellerId: invalid sellerId")
def test_get_items_by_seller_invalid_id(client):
    response = client.get_items_by_seller("invalid")

    assert response.status_code == 400


@allure.title("Get item: repeated requests return consistent data")
def test_get_item_repeated_requests(client, item_payload):
    create_response = client.create_item(item_payload)
    item_id = re.search(r"[0-9a-fA-F-]{36}", create_response.json()["status"]).group()

    response1 = client.get_item(item_id)
    response2 = client.get_item(item_id)

    assert response1.status_code == 200
    assert response2.status_code == 200

    data1 = response1.json()
    data2 = response2.json()

    assert data1 == data2
