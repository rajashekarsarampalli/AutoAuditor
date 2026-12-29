import requests

class ProductClient:

  def __init__(self,base_url):
    self.base_url = base_url 

  def get_product(self,product_id):
    return requests.get(
      f"{self.base_url}/products/{product_id}",
      timeout=10
    )

  def get_products(self, limit=None):
    return requests.get(
      f"{self.base_url}/products",
      params={"limit": limit} if limit is not None else None,
      timeout = 10
    )

  def create_product(self,payload):
    return requests.post(
      f"{self.base_url}/products/add",
      json=payload,
      timeout=10
    )

  