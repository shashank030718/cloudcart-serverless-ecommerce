
import json

from lambdas.validate_order import validate_order

with open("sample_order.json", "r") as file:
    order = json.load(file)

# Test 1: Valid order
result = validate_order(order)
print("TEST 1 PASSED:", result)

# Test 2: Invalid quantity
invalid_order = order.copy()
invalid_order["quantity"] = 0

try:
    validate_order(invalid_order)
except ValueError as e:
    print("TEST 2 PASSED:", e)

# Test 3: Missing customer ID
invalid_order = order.copy()
del invalid_order["customer_id"]

try:
    validate_order(invalid_order)
except ValueError as e:
    print("TEST 3 PASSED:", e)
