import json
from unittest.mock import Mock

from lambdas.lambda_function import lambda_handler

# Simulate an API Gateway request
event = {
    "body": json.dumps({
        "customer_id": "CUST1001",
        "product_id": "PROD101",
        "quantity": 2,
        "unit_price": 45000
    })
}

# Mock database
mock_save = Mock()

# Execute Lambda handler locally
response = lambda_handler(
    event,
    None,
    save_func=mock_save
)

print("Status code:", response["statusCode"])
print("Response:", response["body"])

assert response["statusCode"] == 201
mock_save.assert_called_once()

print("LAMBDA TEST PASSED!")