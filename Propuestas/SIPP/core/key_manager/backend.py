"""Provider-neutral key backend contracts.

Production adapters should map key references to non-exportable KMS/HSM objects.
This module deliberately contains interfaces only; it does not claim a live
provider integration or cryptographic module validation.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ManagedPublicKey:
    key_id: str
    purpose: str
    algorithm: str
    public_key: bytes


class KeyBackend(Protocol):
    """Operations performed by a KMS/HSM without exporting private key bytes."""

    def create_kem_key(self, algorithm: str) -> ManagedPublicKey: ...
    def create_signing_key(self, algorithm: str) -> ManagedPublicKey: ...
    def decapsulate(self, key_id: str, ciphertext: bytes) -> bytes: ...
    def sign(self, key_id: str, message: bytes) -> bytes: ...
    def delete_key(self, key_id: str) -> None: ...
