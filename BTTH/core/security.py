from datetime import datetime, timezone, timedelta
# import bcrypt
from jwt import encode, decode, ExpiredSignatureError, InvalidTokenError
from core.config import settings
from typing import Optional, Any
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def get_password_hash(password):
    return password_hash.hash(password)

def create_access_token(data: dict[str, Any], expires_delta: Optional[timedelta] = None) :
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update(
        {
            "exp": expire
        }
    )
    token:str  = encode(payload=to_encode, key=settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return token

def decode_token(token):
    try:
        payload = decode(
            jwt= token,
            key=settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except ExpiredSignatureError:
        raise Exception("Token hết hạn")
    except InvalidTokenError:
        raise Exception("Token không hợp lệ")