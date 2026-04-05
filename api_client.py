import requests


class ApiClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
            }
        )

    def create_item(self, payload: dict):
        return self.session.post(f"{self.base_url}/api/1/item", json=payload)

    def get_item(self, item_id: str):
        return self.session.get(f"{self.base_url}/api/1/item/{item_id}")

    def get_items_by_seller(self, seller_id: int):
        return self.session.get(f"{self.base_url}/api/1/{seller_id}/item")

    def get_statistic(self, item_id: str):
        return self.session.get(f"{self.base_url}/api/1/statistic/{item_id}")

    def delete_item(self, item_id: str):
        return self.session.delete(f"{self.base_url}/api/2/item/{item_id}")
