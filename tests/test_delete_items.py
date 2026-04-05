import re

import allure


@allure.title("Delete item: success")
def test_delete_item_success(client, item_payload):
    create_response = client.create_item(item_payload)
    item_id = re.search(r"[0-9a-fA-F-]{36}", create_response.json()["status"]).group()

    delete_response = client.delete_item(item_id)
    assert delete_response.status_code == 200

    get_response = client.get_item(item_id)
    assert get_response.status_code == 404


@allure.title("Delete item: not found")
def test_delete_item_not_found(client):
    invalid_id = "00000000-0000-0000-0000-000000000000"

    response = client.delete_item(invalid_id)

    assert response.status_code == 404


@allure.title("Delete item: repeated delete")
def test_delete_item_repeated(client, item_payload):
    create_response = client.create_item(item_payload)
    item_id = re.search(r"[0-9a-fA-F-]{36}", create_response.json()["status"]).group()

    first_delete = client.delete_item(item_id)
    second_delete = client.delete_item(item_id)

    assert first_delete.status_code == 200
    assert second_delete.status_code == 404
