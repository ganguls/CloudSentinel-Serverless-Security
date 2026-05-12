import re
import json
import time
from functools import wraps

# --- THREAT DETECTION PATTERNS (WAF Simulation) ---
SQLI_PATTERNS = [
    r"(?i)UNION\s+SELECT",
    r"(?i)SELECT\s+.*\s+FROM",
    r"(?i)OR\s+1=1",
    r"(?i)DROP\s+TABLE",
    r"--",
    r";"
]

XSS_PATTERNS = [
    r"(?i)<script",
    r"(?i)javascript:",
    r"(?i)onload=",
    r"(?i)onerror=",
    r"(?i)<img\s+src"
]

# --- RATE LIMITING STATE (In-memory for simulation, use DynamoDB in production) ---
# Format: {ip: [timestamp1, timestamp2, ...]}
RATE_LIMIT_STORE = {}
RATE_LIMIT_THRESHOLD = 10  # requests
RATE_LIMIT_WINDOW = 60      # seconds

def check_threats(event):
    """
    Simulate WAF: Check body, query params, and headers for common threats.
    """
    content_to_scan = []
    
    # Scan Query Params
    if event.get("queryStringParameters"):
        content_to_scan.append(json.dumps(event["queryStringParameters"]))
    
    # Scan Body
    if event.get("body"):
        content_to_scan.append(event["body"])
        
    # Scan User Agent
    if event.get("headers"):
        content_to_scan.append(event["headers"].get("User-Agent", ""))

    full_content = " ".join(content_to_scan)

    # Check SQLi
    for pattern in SQLI_PATTERNS:
        if re.search(pattern, full_content):
            return "SQL Injection Detected"

    # Check XSS
    for pattern in XSS_PATTERNS:
        if re.search(pattern, full_content):
            return "XSS Payload Detected"

    # Malformed/Oversized Request check
    if len(full_content) > 10000: # 10KB limit for this demo
        return "Payload size limit exceeded"

    return None

def is_rate_limited(ip):
    """
    Simple Sliding Window Rate Limiting.
    """
    now = time.time()
    if ip not in RATE_LIMIT_STORE:
        RATE_LIMIT_STORE[ip] = []
    
    # Remove old timestamps
    RATE_LIMIT_STORE[ip] = [t for t in RATE_LIMIT_STORE[ip] if t > now - RATE_LIMIT_WINDOW]
    
    if len(RATE_LIMIT_STORE[ip]) >= RATE_LIMIT_THRESHOLD:
        return True
    
    RATE_LIMIT_STORE[ip].append(now)
    return False

def security_layer(f):
    """
    Decorator to wrap Lambda handlers with security logic.
    """
    @wraps(f)
    def wrapper(event, context):
        ip = event.get("requestContext", {}).get("identity", {}).get("sourceIp", "unknown-ip")
        
        # 1. Rate Limiting
        if is_rate_limited(ip):
            print(f"RATE_LIMIT_EVENT: IP {ip} throttled")
            return {
                "statusCode": 429,
                "body": json.dumps({"error": "Too Many Requests", "retry_after": RATE_LIMIT_WINDOW})
            }

        # 2. WAF Threat Detection
        threat = check_threats(event)
        if threat:
            print(f"SECURITY_THREAT_DETECTION: {threat} from IP {ip}")
            return {
                "statusCode": 403,
                "body": json.dumps({"error": "Access Denied", "reason": threat})
            }

        # 3. Authentication (Optional: can be skipped for some endpoints)
        # Note: In real API Gateway, this would often be a Lambda Authorizer
        auth_header = event.get("headers", {}).get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            # For this demo, we'll allow public endpoints to call this if we want, 
            # but usually we'd block here.
            pass

        return f(event, context)
    return wrapper
