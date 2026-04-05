import re

import allure


@allure.title("Get statistics: success")
def test_get_statistics_success(client, item_payload):
    create_response = client.create_item(item_payload)
    item_id = re.search(r"[0-9a-fA-F-]{36}", create_response.json()["status"]).group()

    response = client.get_statistic(item_id)

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    stats = data[0]
    for field in ["likes", "viewCount", "contacts"]:
        assert field in stats


@allure.title("Get statistics: not found")
def test_get_statistics_not_found(client):
    invalid_id = "00000000-0000-0000-0000-000000000000"

    response = client.get_statistic(invalid_id)

    assert response.status_code == 404


@allure.title("Get statistics: invalid sellerId format")
def test_get_statistics_invalid_sellerId_format(client):
    invalid_id = "invalid"

    response = client.get_statistic(invalid_id)

    assert response.status_code == 400
