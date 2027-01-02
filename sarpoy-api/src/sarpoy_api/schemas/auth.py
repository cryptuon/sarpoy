from __future__ import annotations

from pydantic import Field
from pydantic import Field
from .base import CamelModel


class NonceResponse(CamelModel):
    """Response containing the nonce to sign."""
    address: str
    nonce: str
    message: str
    expires_in: int  # seconds
class VerifyRequest(CamelModel):
    """Request to verify a signed message."""
    address: str
    signature: str = Field(..., description="Base58-encoded signature")
    nonce: str


class VerifyResponse(CamelModel):
    """Response after successful verification."""
    access_token: str
    token_type: str = "bearer"
    expires_in: int  # seconds


class AuthUserResponse(CamelModel):
    """User info from authentication."""
    id: int
    address: str
    username: str | None = None
