"""Thin adapter over Open Quantum Safe's liboqs-python bindings.

Research/prototyping integration only. Cryptographic operations are delegated
to liboqs; this module does not implement primitives itself.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any

DEFAULT_KEM = "ML-KEM-768"
DEFAULT_SIGNATURE = "ML-DSA-65"

@dataclass(frozen=True)
class KeyPair:
    """Generated public/private key pair. Keep private_key secret."""
    public_key: bytes
    private_key: bytes

@dataclass(frozen=True)
class Encapsulation:
    """KEM ciphertext and shared secret; never log or publish shared_secret."""
    ciphertext: bytes
    shared_secret: bytes

class PostQuantumProvider:
    """Provides standardized ML-KEM and ML-DSA through liboqs-python."""
    def __init__(self, kem_algorithm: str = DEFAULT_KEM,
                 signature_algorithm: str = DEFAULT_SIGNATURE,
                 oqs_module: Any | None = None) -> None:
        if oqs_module is None:
            try:
                import oqs as oqs_module
            except ImportError as exc:
                raise RuntimeError(
                    "liboqs-python is required; install project dependencies "
                    "and follow its platform setup instructions."
                ) from exc
        self._oqs = oqs_module
        if kem_algorithm not in self._oqs.get_enabled_kem_mechanisms():
            raise ValueError(f"KEM algorithm is not enabled: {kem_algorithm}")
        if signature_algorithm not in self._oqs.get_enabled_sig_mechanisms():
            raise ValueError(f"Signature algorithm is not enabled: {signature_algorithm}")
        self.kem_algorithm = kem_algorithm
        self.signature_algorithm = signature_algorithm

    def generate_kem_keypair(self) -> KeyPair:
        with self._oqs.KeyEncapsulation(self.kem_algorithm) as kem:
            public_key = kem.generate_keypair()
            private_key = kem.export_secret_key()
        return KeyPair(bytes(public_key), bytes(private_key))

    def encapsulate(self, recipient_public_key: bytes) -> Encapsulation:
        with self._oqs.KeyEncapsulation(self.kem_algorithm) as kem:
            ciphertext, shared_secret = kem.encap_secret(recipient_public_key)
        return Encapsulation(bytes(ciphertext), bytes(shared_secret))

    def decapsulate(self, ciphertext: bytes, recipient_private_key: bytes) -> bytes:
        with self._oqs.KeyEncapsulation(self.kem_algorithm, recipient_private_key) as kem:
            return bytes(kem.decap_secret(ciphertext))

    def generate_signature_keypair(self) -> KeyPair:
        with self._oqs.Signature(self.signature_algorithm) as signer:
            public_key = signer.generate_keypair()
            private_key = signer.export_secret_key()
        return KeyPair(bytes(public_key), bytes(private_key))

    def sign(self, message: bytes, private_key: bytes) -> bytes:
        with self._oqs.Signature(self.signature_algorithm, private_key) as signer:
            return bytes(signer.sign(message))

    def verify(self, message: bytes, signature: bytes, public_key: bytes) -> bool:
        with self._oqs.Signature(self.signature_algorithm) as verifier:
            return bool(verifier.verify(message, signature, public_key))
