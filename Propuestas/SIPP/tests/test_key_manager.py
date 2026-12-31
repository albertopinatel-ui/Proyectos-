"""Key-manager tests use a test-only in-memory vault; never use this vault in production."""
import pytest
oqs = pytest.importorskip("oqs", reason="liboqs-python is not installed")
from crypto_engine import PostQuantumProvider
from key_manager import KeyManager

class TestOnlyMemoryVault:
    def __init__(self):
        self._items = {}
    def put(self, key_id, secret):
        self._items[key_id] = bytes(secret)
    def get(self, key_id):
        return self._items[key_id]
    def delete(self, key_id):
        del self._items[key_id]

@pytest.fixture(scope="module")
def manager():
    if "ML-KEM-768" not in oqs.get_enabled_kem_mechanisms():
        pytest.skip("ML-KEM-768 is not enabled")
    if "ML-DSA-65" not in oqs.get_enabled_sig_mechanisms():
        pytest.skip("ML-DSA-65 is not enabled")
    return KeyManager(PostQuantumProvider(oqs_module=oqs), TestOnlyMemoryVault())

def test_managed_kem_key_can_decapsulate(manager):
    recipient = manager.create_kem_key()
    # The peer creates an encapsulation for the returned public key.
    provider = manager._provider
    encapsulated = provider.encapsulate(recipient.public_key)
    recovered = manager.decapsulate(recipient.key_id, encapsulated.ciphertext)
    assert recovered == encapsulated.shared_secret

def test_managed_signing_key_signs(manager):
    key = manager.create_signing_key()
    message = b"SIPP key-manager test"
    signature = manager.sign(key.key_id, message)
    assert manager._provider.verify(message, signature, key.public_key)

def test_delete_removes_key_from_vault(manager):
    key = manager.create_signing_key()
    manager.delete_key(key.key_id)
    with pytest.raises(KeyError):
        manager._vault.get(key.key_id)
