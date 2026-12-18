
import json

from lambdas.order_service import create_order
from lambdas.database import save_order


def lambda_handler(event, context, save_func=save_order):

    try:
        # Read incoming API request
        body = event.get("body", "{}")

        if isinstance(body, str):
            order = json.loads(body)
        else:
            order = body

        # Create order
        result = create_order(
            order,
            save_func=save_func
        )

        return {
            "statusCode": 201,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps(result)
        }

    except (ValueError, json.JSONDecodeError) as error:

        return {
            "statusCode": 400,
            "body": json.dumps({
                "error": str(error)
            })
        }

    except Exception:

        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": "Internal server error"
            })
        }
