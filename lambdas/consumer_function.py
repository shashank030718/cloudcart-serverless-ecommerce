
import json
import logging
import os
import boto3

from botocore.exceptions import ClientError
from lambdas.database import save_order


logger = logging.getLogger()
logger.setLevel(logging.INFO)

sns = boto3.client("sns", region_name="ap-south-1")

SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]


def create_notification(order):

    return {
        "message": "Your order has been processed successfully!",
        "customer_name": order["customer_name"],
        "customer_id": order["customer_id"],
        "email": order["email"],
        "order_id": order["order_id"],
        "product": order["product_name"],
        "quantity": order["quantity"],
        "unit_price": str(order["unit_price"]),
        "total_amount": str(order["total_amount"]),
        "status": order["status"]
    }


def lambda_handler(event, context):

    for record in event.get("Records", []):

        try:
            order = json.loads(record["body"])

            # Save order to DynamoDB
            save_order(order)

            logger.info(
                "Order processed successfully: %s",
                order["order_id"]
            )

            # Publish order notification
            notification = create_notification(order)

            response = sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Subject="Your CloudCart Order Confirmation",
                Message=json.dumps(notification, indent=4)
            )

            logger.info(
                "SNS notification published. MessageId: %s",
                response["MessageId"]
            )

        except ClientError as error:

            error_code = error.response["Error"]["Code"]

            if error_code == "ConditionalCheckFailedException":
                logger.info(
                    "Duplicate order message ignored"
                )
                continue

            logger.exception(
                "AWS service operation failed"
            )
            raise

        except Exception:
            logger.exception(
                "Order processing failed"
            )
            raise

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "SQS messages processed successfully"
        })
    }
