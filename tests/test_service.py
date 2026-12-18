
import json
from unittest.mock import Mock

from lambdas.order_service import create_order

# Load sample order
with open("sample_order.json", "r") as file:
    order = json.load(file)

# Mock database operation
mock_save = Mock()

# Execute service
result = create_order(order, save_func=mock_save)

# Verify database function was called
mock_save.assert_called_once()

print("Order service executed successfully!")
print("Database save operation verified!")
print(result)
