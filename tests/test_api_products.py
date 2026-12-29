import pytest
from jsonschema import validate

from api.product_schema import PRODUCT_SCHEMA


@pytest.mark.parametrize("product_id", [1, 2, 3, 4, 5])
def test_get_product(product_client, product_id):

    response = product_client.get_product(product_id)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_id
    assert data["price"] > 0
    assert isinstance(data["title"], str)
    assert data["title"].strip()


def test_product_schema(product_client):

    response = product_client.get_product(1)

    assert response.status_code == 200

    validate(
        instance=response.json(),
        schema=PRODUCT_SCHEMA
    )


def test_unique_product_ids(product_client):
    response = product_client.get_products(limit=30)

    assert response.status_code == 200

    products = response.json()["products"]
    assert len(products) == 30

    product_ids = [product["id"] for product in products]
    unique_product_ids = set(product_ids)

    assert len(product_ids) == len(unique_product_ids)