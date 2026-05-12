import json
from utils import generate_token, hash_password

# Mock Database for Users (Simulating DynamoDB Users table)
MOCK_USERS = {
    "admin": hash_password("password123"),
    "security_analyst": hash_password("threat_hunter_2024")
}

def lambda_handler(event, context):
    """
    Handle Login requests and issue JWTs.
    Expected Body: {"username": "...", "password": "..."}
    """
    try:
        body = json.loads(event.get("body", "{}"))
        username = body.get("username")
        password = body.get("password")

        if not username or not password:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Username and password required"})
            }

        # Validate Credentials
        hashed_input = hash_password(password)
        if username in MOCK_USERS and MOCK_USERS[username] == hashed_input:
            token = generate_token(username)
            return {
                "statusCode": 200,
                "headers": {
                    "Access-Control-Allow-Origin": "*",
                    "Content-Type": "application/json"
                },
                "body": json.dumps({
                    "message": "Login successful",
                    "token": token
                })
            }
        
        return {
            "statusCode": 401,
            "body": json.dumps({"error": "Invalid credentials"})
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
