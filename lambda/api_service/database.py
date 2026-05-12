import os
import boto3
from botocore.exceptions import ClientError

# Set this to True to use real DynamoDB (requires credentials)
USE_REAL_AWS = os.environ.get("USE_REAL_AWS", "False") == "True"

class DynamoDBMock:
    """Mock DynamoDB for local development/demonstration"""
    def __init__(self):
        self.data = {}

    def put_item(self, TableName, Item):
        if TableName not in self.data:
            self.data[TableName] = []
        self.data[TableName].append(Item)
        return {"ResponseMetadata": {"HTTPStatusCode": 200}}

    def scan(self, TableName):
        return {"Items": self.data.get(TableName, [])}

    def get_item(self, TableName, Key):
        items = self.data.get(TableName, [])
        for item in items:
            match = True
            for k, v in Key.items():
                if item.get(k) != v:
                    match = False
                    break
            if match:
                return {"Item": item}
        return {}

# Instantiate client
if USE_REAL_AWS:
    db = boto3.resource('dynamodb')
else:
    db = DynamoDBMock()

def save_log(log_entry):
    """Save security logs to DynamoDB"""
    try:
        if USE_REAL_AWS:
            table = db.Table('SecurityLogs')
            table.put_item(Item=log_entry)
        else:
            db.put_item(TableName='SecurityLogs', Item=log_entry)
    except Exception as e:
        print(f"Failed to log to DB: {e}")

def get_data(user_id):
    """Retrieve user data from DynamoDB"""
    # ... logic for real vs mock ...
    return [{"id": "1", "content": "Sample Record for " + user_id}]
