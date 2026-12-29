PRODUCT_SCHEMA = {
    "type": "object",

    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string", "minLength": 1},
        "price": {"type": "number", "exclusiveMinimum": 0}
    },

    "required": ["id", "title", "price"]
}