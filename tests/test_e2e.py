import re

import allure


@allure.title("E2E: full item lifecycle")
def test_full_item_lifecycle(client, item_payload):
    with allure.step("Create item"):
        create_response = client.create_item(item_payload)
        assert create_response.status_code == 200
        item_id = re.search(r"[0-9a-fA-F-]{36}", create_response.json()["status"]).group()
        seller_id = item_payload["sellerID"]

    with allure.step("Get item by id"):
        get_response = client.get_item(item_id)
        assert get_response.status_code == 200
        item = get_response.json()[0]
        assert item["id"] == item_id
        assert item["sellerId"] == seller_id

    with allure.step("Get items by sellerId"):
        list_response = client.get_items_by_seller(seller_id)
        assert list_response.status_code == 200
        assert any(i["id"] == item_id for i in list_response.json())

    with allure.step("Get statistics"):
        stat_response = client.get_statistic(item_id)
        assert stat_response.status_code == 200

    with allure.step("Delete item"):
        delete_response = client.delete_item(item_id)
        assert delete_response.status_code == 200

    with allure.step("Verify item is deleted"):
        get_after_delete = client.get_item(item_id)
        assert get_after_delete.status_code == 404
