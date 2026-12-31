"""Development-only liboqs adapter with exportable private-key storage.

NOT a KMS/HSM. Private key bytes transit through this process. Never use with
production secrets.
"""
from __future__ import annotations
from uuid import uuid4

from crypto_engine import PostQuantumProvider
from key_manager.backend import ManagedPublicKey


class LibOQSExportableBackend:
    def __init__(self, provider: PostQuantumProvider, vault) -> None:
        self._provider = provider
        self._vault = vault

    def create_kem_key(self, algorithm: str) -> ManagedPublicKey:
        if algorithm != self._provider.kem_algorithm:
            raise ValueError("Requested KEM algorithm does not match provider")
        pair = self._provider.generate_kem_keypair()
        key_id = str(uuid4())
        self._vault.put(key_id, pair.private_key)
        return ManagedPublicKey(key_id, "kem", algorithm, pair.public_key)

    def create_signing_key(self, algorithm: str) -> ManagedPublicKey:
        if algorithm != self._provider.signature_algorithm:
            raise ValueError("Requested signature algorithm does not match provider")
        pair = self._provider.generate_signature_keypair()
        key_id = str(uuid4())
        self._vault.put(key_id, pair.private_key)
        return ManagedPublicKey(key_id, "signing", algorithm, pair.public_key)

    def decapsulate(self, key_id: str, ciphertext: bytes) -> bytes:
        return self._provider.decapsulate(ciphertext, self._vault.get(key_id))

    def sign(self, key_id: str, message: bytes) -> bytes:
        return self._provider.sign(message, self._vault.get(key_id))

    def delete_key(self, key_id: str) -> None:
        self._vault.delete(key_id)
