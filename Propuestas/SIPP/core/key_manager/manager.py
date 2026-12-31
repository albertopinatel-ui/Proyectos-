"""Key lifecycle orchestration with an external secret-vault boundary.

Private key bytes are passed directly to KeyVault and are never returned by
this module's public API. Implementations of KeyVault must use an appropriately
protected KMS/HSM or equivalent secret-management service. No production vault
backend is included here.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol
from uuid import uuid4

from crypto_engine import PostQuantumProvider


class KeyVault(Protocol):
    """Contract for a protected secret store; implementations own access control."""
    def put(self, key_id: str, secret: bytes) -> None: ...
    def get(self, key_id: str) -> bytes: ...
    def delete(self, key_id: str) -> None: ...


@dataclass(frozen=True)
class ManagedPublicKey:
    """Non-secret key metadata returned to callers."""
    key_id: str
    purpose: str
    algorithm: str
    public_key: bytes


class KeyManager:
    """Coordinates key generation and secret storage without exposing private keys."""
    def __init__(self, provider: PostQuantumProvider, vault: KeyVault) -> None:
        self._provider = provider
        self._vault = vault

    def create_kem_key(self) -> ManagedPublicKey:
        pair = self._provider.generate_kem_keypair()
        key_id = str(uuid4())
        self._vault.put(key_id, pair.private_key)
        return ManagedPublicKey(key_id, "kem", self._provider.kem_algorithm, pair.public_key)

    def create_signing_key(self) -> ManagedPublicKey:
        pair = self._provider.generate_signature_keypair()
        key_id = str(uuid4())
        self._vault.put(key_id, pair.private_key)
        return ManagedPublicKey(key_id, "signing", self._provider.signature_algorithm, pair.public_key)

    def decapsulate(self, key_id: str, ciphertext: bytes) -> bytes:
        private_key = self._vault.get(key_id)
        return self._provider.decapsulate(ciphertext, private_key)

    def sign(self, key_id: str, message: bytes) -> bytes:
        private_key = self._vault.get(key_id)
        return self._provider.sign(message, private_key)

    def delete_key(self, key_id: str) -> None:
        """Request deletion from the configured vault; backend guarantees vary."""
        self._vault.delete(key_id)
