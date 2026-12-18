
import boto3
from botocore.exceptions import ClientError

# Connect to DynamoDB
dynamodb = boto3.resource(
    "dynamodb",
    region_name="ap-south-1"
)

# Reference the existing table
table = dynamodb.Table("Orders")


def save_order(order):

    try:
        response = table.put_item(
            Item=order,
            ConditionExpression="attribute_not_exists(order_id)"
        )

        print("Order successfully saved!")
        return response

    except ClientError as error:
        print("Error saving order:", error)
        raise


def get_order(customer_id, order_id):

    response = table.get_item(
        Key={
            "customer_id": customer_id,
            "order_id": order_id
        }
    )

    return response.get("Item")


if __name__ == "__main__":

    sample_order = {
        "customer_id": "CUST1001",
        "order_id": "TEST-ORDER-001",
        "product_id": "PROD101",
        "quantity": 2,
        "total_amount": 90000,
        "status": "PENDING"
    }

    save_order(sample_order)

    result = get_order(
        "CUST1001",
        "TEST-ORDER-001"
    )

    print("Retrieved order:", result)
