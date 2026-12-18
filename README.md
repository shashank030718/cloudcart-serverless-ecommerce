\# CloudCart – Serverless E-Commerce Application



CloudCart is a serverless e-commerce application built using AWS services and Python. It allows customers to browse products and place orders through a web-based interface. Orders are processed asynchronously using Amazon SQS and AWS Lambda.



\## Architecture



\*\*Order processing flow:\*\*



Customer Browser → CloudFront + S3 → API Gateway → Producer Lambda → SQS → Consumer Lambda → DynamoDB + SNS



\## AWS Services Used



| Service | Purpose |

|---|---|

| Amazon S3 | Stores frontend application files |

| Amazon CloudFront | Delivers frontend content over HTTPS |

| Amazon API Gateway | Exposes the order submission API |

| AWS Lambda | Validates and processes orders |

| Amazon SQS | Enables asynchronous order processing |

| Amazon DynamoDB | Stores order records |

| Amazon SNS | Publishes order status notifications |

| Amazon CloudWatch | Lambda logging and troubleshooting |

| AWS IAM | Controls permissions between services |



\## Features



\- Responsive e-commerce frontend.

\- Product selection and quantity validation.

\- REST API integration using API Gateway.

\- Asynchronous order processing using SQS.

\- Producer and consumer Lambda functions.

\- Order storage in DynamoDB.

\- Notification publishing through SNS.

\- Dead-letter queue (DLQ) for failed message handling.

\- Static frontend hosting using S3 and CloudFront.



\## Technology Stack



\- Python 3.12

\- HTML5, CSS3, JavaScript

\- AWS Lambda

\- Amazon API Gateway

\- Amazon SQS and SNS

\- Amazon DynamoDB

\- Amazon S3 and CloudFront

\- Git and GitHub



\## Project Structure



```text

cloudcart-serverless-ecommerce/

│

├── docs/

│   ├── consumer-dynamodb-policy.json

│   ├── consumer-sns-policy.json

│   ├── consumer-sqs-policy.json

│   └── producer-sqs-policy.json

│

├── frontend/

│   ├── index.html

│   ├── style.css

│   └── app.js

│

├── lambdas/

│   ├── producer\_function.py

│   ├── consumer\_function.py

│   ├── validate\_order.py

│   ├── database.py

│   └── \_\_init\_\_.py

│

├── tests/

│   ├── test\_lambda.py

│   ├── test\_order.py

│   └── test\_service.py

│

└── .gitignore

```



\## Running the Frontend Locally



1\. Clone the repository.

2\. Open the project directory.

3\. Start a local HTTP server:



```bash

python -m http.server 5500

```



4\. Open `http://localhost:5500/frontend/` in your browser.



The frontend API configuration must point to a deployed API Gateway endpoint.



\## Testing



Run the Python tests from the project root using:



```bash

python -m unittest discover -s tests -v

```



\## Deployment



The frontend is hosted on Amazon S3 and distributed through CloudFront.



The backend uses API Gateway, Lambda, SQS, DynamoDB and SNS to process orders asynchronously.



\## Future Improvements



\- Infrastructure as Code using Terraform.

\- Automated CI/CD using GitHub Actions.

\- AWS deployment automation using GitHub Actions OIDC.

\- Monitoring dashboards and alerts.

\- Improved order status management and notification reliability.

\- Automated integration testing.



\## Project Status



The core serverless order-processing application has been deployed and tested on AWS.



\*\*Author:\*\* Shashank



