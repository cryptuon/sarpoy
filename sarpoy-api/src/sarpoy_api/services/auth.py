from __future__ import annotations

import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import Depends, HTTPException, status
from jose import JWTError, jwt
from solders.pubkey import Pubkey
from solders.signature import Signature

from ..core.config import settings
from ..db.models import User
from ..db.init import is_db_connected


# Nonce expiration in minutes
NONCE_EXPIRATION_MINUTES = 5
# JWT expiration in hours
JWT_EXPIRATION_HOURS = 24


class AuthError(Exception):
    pass


def generate_nonce(address: str) -> str:
    """Generate a nonce for the given wallet address."""
    return f"sarpoy-auth-{secrets.token_hex(16)}-{int(datetime.now(timezone.utc).timestamp())}"


def create_nonce_message(address: str, nonce: str) -> str:
    """Create the message to be signed by the wallet."""
    return f"Sign this message to authenticate with Sarpoy.\n\nNonce: {nonce}\nWallet: {address}"
def verify_signature(address: str, nonce: str, signature: str) -> bool:
    """
    Verify that the signature matches the nonce message signed by the address.

    Args:
        address: The wallet address
        nonce: The nonce that was signed
        signature: The base58-encoded signature

    Returns:
        True if signature is valid, False otherwise
    """
    try:
        message = create_nonce_message(address, nonce)
        pubkey = Pubkey.from_string(address)
        sig = Signature.from_string(signature)
        return sig.verify(bytes(pubkey), message.encode("utf-8"))
    except ValueError:
        return False


def create_access_token(address: str, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT token for the given address."""
    if expires_delta is None:
        expires_delta = timedelta(hours=JWT_EXPIRATION_HOURS)

    now = datetime.now(timezone.utc)
    expire = now + expires_delta

    payload = {
        "sub": address,
        "exp": expire,
        "iat": now,
        "type": "access",
    }

    return jwt.encode(payload, settings.jwt_secret, algorithm="HS256")


def decode_token(token: str) -> str:
    """
    Decode and verify a JWT token.

    Returns:
        The wallet address from the token

    Raises:
        AuthError: If token is invalid or expired
    """
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])
        address: str = payload.get("sub")
        if address is None:
            raise AuthError("Invalid token: missing subject")
        return address
    except JWTError as e:
        raise AuthError(f"Invalid token: {e}")


async def get_current_address(
    authorization: str | None = None,
) -> str:
    """
    FastAPI dependency to extract and verify the JWT token from Authorization header.

    Usage:
        @router.get("/protected")
        async def protected_route(address: str = Depends(get_current_address)):
            ...
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authorization header",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Extract token from "Bearer <token>" format
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization header format",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = parts[1]
    address = decode_token(token)
    return address


async def get_or_create_user(address: str) -> User:
    """Get an existing user or create a new one."""
    if not is_db_connected():
        raise AuthError("Database not connected")

    user = await User.get_or_none(address=address)
    if user is None:
        user = await User.create(address=address, network="solana")
    return user
