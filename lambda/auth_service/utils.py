import jwt
import datetime
import os
import hashlib

# Secret Key simulation (In production, use AWS Secrets Manager)
SECRET_KEY = os.environ.get("JWT_SECRET", "super-secret-key-for-demo-purposes")
ALGORITHM = "HS256"

def hash_password(password):
    """Simple hash for demo; use bcrypt in production"""
    return hashlib.sha256(password.encode()).hexdigest()

def generate_token(user_id):
    """Generate a JWT token valid for 1 hour"""
    payload = {
        "user_id": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1),
        "iat": datetime.datetime.utcnow()
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token):
    """Verify the JWT token"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return {"error": "Token expired"}
    except jwt.InvalidTokenError:
        return {"error": "Invalid token"}
