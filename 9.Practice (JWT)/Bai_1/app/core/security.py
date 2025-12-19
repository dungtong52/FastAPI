import bcrypt
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt, JWTError

from app.core.config import settings

# --- Password Hashing (Sử dụng bcrypt trực tiếp thay cho passlib) ---
def hash_password(password: str) -> str:
    # Chuyển đổi password sang bytes (mặc định utf-8)
    pwd_bytes = password.encode('utf-8')
    
    # Tạo salt và hash
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    
    return hashed_password.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Kiểm tra mật khẩu thô so với bản hash đã lưu trong DB"""
    try:
        return bcrypt.checkpw(
            plain_password.encode('utf-8'), 
            hashed_password.encode('utf-8')
        )
    except Exception:
        return False


# --- JWT ---
def create_access_token(
    subject: str,
    expires_delta: Optional[timedelta] = None
) -> str:
    """Tạo JWT token với subject (id hoặc email)"""
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    payload = {
        "sub": str(subject),
        "exp": expire,
    }
    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_access_token(token: str) -> str:
    """Giải mã JWT token, trả về subject nếu hợp lệ"""
    try:
        payload = jwt.decode(
            token, 
            settings.JWT_SECRET_KEY, 
            algorithms=[settings.JWT_ALGORITHM]
        )
        subject: str = payload.get("sub")
        if subject is None:
            raise JWTError("Missing subject in token")
        return subject
    except JWTError as e:
        raise JWTError(f"Token invalid or expired: {str(e)}")