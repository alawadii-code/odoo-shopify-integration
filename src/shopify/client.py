class ShopifyClient:
    def __init__(self, shop_url, access_token):
        self.shop_url = shop_url
        self.access_token = access_token
        self.headers = {
            "Content-Type": "application/json",
            "X-Shopify-Access-Token": self.access_token
        }

    def get_products(self):
        url = f"https://{self.shop_url}/admin/api/2025-01/products.json"
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            return response.json().get("products", [])
        else:
            raise Exception(f"Failed to fetch products: {response.text}")

    def create_product(self, product_data):
        url = f"https://{self.shop_url}/admin/api/2025-01/products.json"
        response = requests.post(url, json={"product": product_data}, headers=self.headers)
        if response.status_code == 201:
            return response.json().get("product")
        else:
            raise Exception(f"Failed to create product: {response.text}")

    def update_product(self, product_id, product_data):
        url = f"https://{self.shop_url}/admin/api/2025-01/products/{product_id}.json"
        response = requests.put(url, json={"product": product_data}, headers=self.headers)
        if response.status_code == 200:
            return response.json().get("product")
        else:
            raise Exception(f"Failed to update product: {response.text}")

    def delete_product(self, product_id):
        url = f"https://{self.shop_url}/admin/api/2025-01/products/{product_id}.json"
        response = requests.delete(url, headers=self.headers)
        if response.status_code == 200:
            return True
        else:
            raise Exception(f"Failed to delete product: {response.text}")