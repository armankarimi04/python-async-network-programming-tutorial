# > pip install boto3

import json
import boto3
import requests

def lambda_handler(event, context):
    response = requests.get("https://example.com")
    data = response.json()
    # process data
    return {
        'statusCode': 200,
        'body': json.dumps(data)
    }