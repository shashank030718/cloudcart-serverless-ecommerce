
import json
import os
import boto3

from botocore.exceptions import ClientError
from lambdas.validate_order import validate_order


sqs = boto3.client("sqs", region_name="ap-south-1")

QUEUE_URL = os.environ.get("ORDER_QUEUE_URL")


def send_order_to_queue(order):

    if not QUEUE_URL:
        raise RuntimeError(
            "ORDER_QUEUE_URL environment variable is missing"
        )

    response = sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(order)
    )

    return response


def lambda_handler(event, context):

    try:
        body = event.get("body", {})

        if isinstance(body, str):
            body = json.loads(body)

        if not isinstance(body, dict):
            raise ValueError("Request body must be a JSON object")

        # Validate customer and order details
        validated_order = validate_order(body)

        # Send validated order to SQS
        queue_response = send_order_to_queue(validated_order)

        print(
            f"Order sent to SQS. Message ID: "
            f"{queue_response['MessageId']}"
        )

        return {
            "statusCode": 202,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "message": "Order accepted for processing",
                "order": validated_order
            })
        }

    except (ValueError, json.JSONDecodeError) as error:

        return {
            "statusCode": 400,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "error": str(error)
            })
        }

    except (ClientError, RuntimeError) as error:

        print(f"Queue error: {error}")

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "error": "Unable to submit order for processing"
            })
        }
