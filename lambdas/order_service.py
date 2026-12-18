
from lambdas.validate_order import validate_order
from lambdas.database import save_order


def create_order(order, save_func=save_order):

    # Step 1: Validate order
    validated_order = validate_order(order)

    # Step 2: Save order in DynamoDB
    save_func(validated_order)

    # Step 3: Return confirmation
    return {
        "message": "Order created successfully",
        "order": validated_order
    }
