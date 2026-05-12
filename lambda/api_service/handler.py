import json
import time
import uuid
from middleware import security_layer
from database import save_log, get_data
import sys
import os

# Add parent directory to path for imports if needed
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'auth_service')))
try:
    from utils import verify_token
except ImportError:
    # Fallback if structure is flat in production layer
    from auth_service.utils import verify_token

@security_layer
def lambda_handler(event, context):
    """
    Main API Handler with Security Middleware.
    """
    path = event.get("path", "/")
    method = event.get("httpMethod", "GET")
    ip = event.get("requestContext", {}).get("identity", {}).get("sourceIp", "unknown")
    
    # --- AUTHENTICATION CHECK ---
    auth_header = event.get("headers", {}).get("Authorization")
    user_id = "anonymous"
    
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
        decoded = verify_token(token)
        if "error" in decoded:
            return {
                "statusCode": 401,
                "body": json.dumps({"error": "Unauthorized", "details": decoded["error"]})
            }
        user_id = decoded.get("user_id")

    # --- LOGGING REQUEST ---
    log_entry = {
        "log_id": str(uuid.uuid4()),
        "timestamp": int(time.time()),
        "ip": ip,
        "endpoint": f"{method} {path}",
        "user_id": user_id,
        "status": 200
    }
    
    # --- ROUTING ---
    if method == "GET" and path == "/data":
        items = get_data(user_id)
        response_body = {"items": items}
        status_code = 200
    elif method == "POST" and path == "/data":
        # Simulate data creation
        body = json.loads(event.get("body", "{}"))
        response_body = {"message": "Data created successfully", "id": str(uuid.uuid4())}
        status_code = 201
    else:
        response_body = {"message": "Endpoint not found"}
        status_code = 404

    # Save final log
    log_entry["status"] = status_code
    save_log(log_entry)

    return {
        "statusCode": status_code,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Content-Type": "application/json",
            "X-Security-Header": "CloudSentinel-Protected"
        },
        "body": json.dumps(response_body)
    }
