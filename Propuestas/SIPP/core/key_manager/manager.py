"""Provider-neutral orchestration for managed cryptographic keys."""
from __future__ import annotations

from key_manager.backend import KeyBackend, ManagedPublicKey


class KeyManager:
    """Coordinates key operations through a backend; never handles private bytes."""

    def __init__(self, backend: KeyBackend) -> None:
        self._backend = backend

    def create_kem_key(self, algorithm: str) -> ManagedPublicKey:
        return self._backend.create_kem_key(algorithm)

    def create_signing_key(self, algorithm: str) -> ManagedPublicKey:
        return self._backend.create_signing_key(algorithm)

    def decapsulate(self, key_id: str, ciphertext: bytes) -> bytes:
        return self._backend.decapsulate(key_id, ciphertext)

    def sign(self, key_id: str, message: bytes) -> bytes:
        return self._backend.sign(key_id, message)

    def delete_key(self, key_id: str) -> None:
        self._backend.delete_key(key_id)
