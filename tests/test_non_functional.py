import re
import time

import allure


@allure.title("Performance: response time under threshold")
def test_response_time(client, item_payload):
    start = time.time()

    response = client.create_item(item_payload)

    duration = (time.time() - start) * 1000

    assert response.status_code == 200
    assert duration < 500


@allure.title("Stability: repeated requests without errors")
def test_stability_multiple_requests(client, item_payload):
    create_response = client.create_item(item_payload)
    item_id = re.search(r"[0-9a-fA-F-]{36}", create_response.json()["status"]).group()

    for _ in range(5):
        response = client.get_item(item_id)
        assert response.status_code == 200
