
import uuid
import re


# Temporary trusted product catalog.
# Prices are controlled by the backend, not the browser.
PRODUCT_CATALOG = {
    "PROD701": {
        "name": "Wireless Mouse",
        "unit_price": 799
    },
    "PROD702": {
        "name": "Mechanical Keyboard",
        "unit_price": 1999
    },
    "PROD703": {
        "name": "USB-C Hub",
        "unit_price": 1299
    }
}


def validate_order(order):

    # 1. Validate required fields
    required_fields = [
        "customer_name",
        "email",
        "product_id",
        "quantity"
    ]

    for field in required_fields:
        if field not in order:
            raise ValueError(f"Missing field: {field}")

    # 2. Validate customer name
    customer_name = order["customer_name"]

    if not isinstance(customer_name, str) or not customer_name.strip():
        raise ValueError("Invalid customer name")

    # 3. Validate email
    email = order["email"]

    if not isinstance(email, str) or not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()
    ):
        raise ValueError("Invalid email address")

    # 4. Validate quantity
    quantity = order["quantity"]

    if (
        not isinstance(quantity, int)
        or isinstance(quantity, bool)
        or quantity <= 0
    ):
        raise ValueError("Quantity must be a positive integer")

    # 5. Find product in trusted catalog
    product_id = order["product_id"]

    if product_id not in PRODUCT_CATALOG:
        raise ValueError("Invalid product ID")

    product = PRODUCT_CATALOG[product_id]

    # 6. Generate unique IDs
    customer_id = f"CUST-{uuid.uuid4()}"
    order_id = str(uuid.uuid4())

    # 7. Calculate total using backend price
    unit_price = product["unit_price"]
    total_amount = quantity * unit_price

    # 8. Return validated order
    return {
        "customer_id": customer_id,
        "order_id": order_id,
        "customer_name": customer_name.strip(),
        "email": email.strip().lower(),
        "product_id": product_id,
        "product_name": product["name"],
        "quantity": quantity,
        "unit_price": unit_price,
        "total_amount": total_amount,
        "status": "PENDING"
    }
