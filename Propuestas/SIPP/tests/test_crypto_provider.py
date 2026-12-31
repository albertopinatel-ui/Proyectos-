"""Integration tests for the liboqs-backed adapter."""
import pytest
oqs = pytest.importorskip("oqs", reason="liboqs-python is not installed")
from sipp.crypto_engine import PostQuantumProvider

@pytest.fixture(scope="module")
def provider():
    if "ML-KEM-768" not in oqs.get_enabled_kem_mechanisms():
        pytest.skip("ML-KEM-768 is not enabled in this liboqs build")
    if "ML-DSA-65" not in oqs.get_enabled_sig_mechanisms():
        pytest.skip("ML-DSA-65 is not enabled in this liboqs build")
    return PostQuantumProvider(oqs_module=oqs)

def test_ml_kem_shared_secret_matches(provider):
    recipient = provider.generate_kem_keypair()
    encapsulated = provider.encapsulate(recipient.public_key)
    recovered = provider.decapsulate(encapsulated.ciphertext, recipient.private_key)
    assert recovered == encapsulated.shared_secret

def test_ml_dsa_signature_verifies(provider):
    keys = provider.generate_signature_keypair()
    message = b"SIPP integration test message"
    signature = provider.sign(message, keys.private_key)
    assert provider.verify(message, signature, keys.public_key)

def test_ml_dsa_rejects_modified_message(provider):
    keys = provider.generate_signature_keypair()
    signature = provider.sign(b"original", keys.private_key)
    assert not provider.verify(b"modified", signature, keys.public_key)
