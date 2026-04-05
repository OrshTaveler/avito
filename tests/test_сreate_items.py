import re

import allure


@allure.title("Create item: success")
def test_create_item_success(client, item_payload):
    response = client.create_item(item_payload)

    assert response.status_code == 200

    data = response.json()

    assert "status" in data

    match = re.search(r"[0-9a-fA-F-]{36}", data["status"])
    assert match is not None


@allure.title("Create item: same payload creates different item ids")
def test_create_item_twice_returns_different_ids(client, item_payload):
    response1 = client.create_item(item_payload)
    response2 = client.create_item(item_payload)

    assert response1.status_code == 200
    assert response2.status_code == 200

    id1 = re.search(r"[0-9a-fA-F-]{36}", response1.json()["status"]).group()
    id2 = re.search(r"[0-9a-fA-F-]{36}", response2.json()["status"]).group()

    assert id1 != id2


@allure.title("Create item: missing required field name")
def test_create_item_without_name(client, item_payload):
    item_payload.pop("name")

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: missing required field price")
def test_create_item_without_price(client, item_payload):
    item_payload.pop("price")

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: missing required field sellerId")
def test_create_item_without_seller_id(client, item_payload):
    item_payload.pop("sellerID")

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: missing required field likes")
def test_create_item_without_likes(client, item_payload):
    item_payload["statistics"].pop("likes")

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: missing required field viewCount")
def test_create_item_without_view_count(client, item_payload):
    item_payload["statistics"].pop("viewCount")

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: missing required field contacts")
def test_create_item_without_contacts(client, item_payload):
    item_payload["statistics"].pop("contacts")

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: invalid type for name")
def test_create_item_invalid_name_type(client, item_payload):
    item_payload["name"] = 123

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: invalid type for price")
def test_create_item_invalid_price_type(client, item_payload):
    item_payload["price"] = "invalid"

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: invalid type for sellerId")
def test_create_item_invalid_seller_id_type(client, item_payload):
    item_payload["sellerID"] = "invalid"

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: invalid type for likes")
def test_create_item_invalid_likes_type(client, item_payload):
    item_payload["statistics"]["likes"] = "invalid"

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: invalid type for viewCount")
def test_create_item_invalid_view_count_type(client, item_payload):
    item_payload["statistics"]["viewCount"] = "invalid"

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: invalid type for contacts")
def test_create_item_invalid_contacts_type(client, item_payload):
    item_payload["statistics"]["contacts"] = "invalid"

    response = client.create_item(item_payload)

    assert response.status_code == 400
    assert "message" in response.json()["result"]


@allure.title("Create item: minimum sellerId boundary")
def test_create_item_min_seller_id(client, item_payload):
    item_payload["sellerID"] = 111111

    response = client.create_item(item_payload)

    assert response.status_code == 200
    assert re.search(r"[0-9a-fA-F-]{36}", response.json()["status"])


@allure.title("Create item: maximum sellerId boundary")
def test_create_item_max_seller_id(client, item_payload):
    item_payload["sellerID"] = 999999

    response = client.create_item(item_payload)

    assert response.status_code == 200
    assert re.search(r"[0-9a-fA-F-]{36}", response.json()["status"])


@allure.title("Create item: minimum price boundary")
def test_create_item_min_price(client, item_payload):
    item_payload["price"] = 1

    response = client.create_item(item_payload)

    assert response.status_code == 200


@allure.title("Create item: large price boundary")
def test_create_item_large_price(client, item_payload):
    item_payload["price"] = 2**31 - 1

    response = client.create_item(item_payload)

    assert response.status_code == 200


@allure.title("Create item: negative price")
def test_create_item_negative_price(client, item_payload):
    item_payload["price"] = -1

    response = client.create_item(item_payload)

    assert response.status_code == 400


@allure.title("Create item: likes must be zero on creation")
def test_create_item_likes_not_zero(client, item_payload):
    item_payload["statistics"]["likes"] = 1

    response = client.create_item(item_payload)

    assert response.status_code == 400


@allure.title("Create item: viewCount must be zero on creation")
def test_create_item_view_count_not_zero(client, item_payload):
    item_payload["statistics"]["viewCount"] = 1

    response = client.create_item(item_payload)

    assert response.status_code == 400


@allure.title("Create item: contacts must be zero on creation")
def test_create_item_contacts_not_zero(client, item_payload):
    item_payload["statistics"]["contacts"] = 1

    response = client.create_item(item_payload)

    assert response.status_code == 400
