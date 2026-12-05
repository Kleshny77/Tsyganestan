import os
import secrets

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./travel.db")
APP_ENV = os.getenv("APP_ENV", "production").strip().lower()
ALGORITHM = os.getenv("ALGORITHM", "HS256")
KEY_LENGTHS = {"HS256": 32, "HS384": 48, "HS512": 64}
if ALGORITHM not in KEY_LENGTHS:
    raise RuntimeError("ALGORITHM must be HS256, HS384, or HS512")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

SECRET_KEY = os.getenv("SECRET_KEY", "").strip()
if not SECRET_KEY and APP_ENV in {"development", "test"}:
    SECRET_KEY = secrets.token_urlsafe(64)
if len(SECRET_KEY.encode("utf-8")) < KEY_LENGTHS[ALGORITHM]:
    raise RuntimeError(f"SECRET_KEY must be configured with at least {KEY_LENGTHS[ALGORITHM]} bytes")
