
import secrets

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from app.config import APP_API_KEY

api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def require_api_key(
    api_key: str | None = Depends(api_key_header)
):
    if not APP_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="Authentication unavailable"
        )

    if not api_key or not secrets.compare_digest(
        api_key.encode(), APP_API_KEY.encode()
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )
