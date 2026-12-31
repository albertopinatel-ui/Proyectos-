"""Key-manager tests use a test-only in-memory vault; never use this vault in production."""

import pytest

oqs = pytest.importorskip("oqs", reason="liboqs-python is not installed")
from crypto_engine import PostQuantumProvider
from key_manager import KeyManager


class InMemoryTestVault:
    def __init__(self):
        self._items = {}
    def put(self, key_id, secret):
        self._items[key_id] = bytes(secret)
    def get(self, key_id):
        return self._items[key_id]
    def delete(self, key_id):
        del self._items[key_id]


@pytest.fixture(scope="module")
def key_manager_components():
    if "ML-KEM-768" not in oqs.get_enabled_kem_mechanisms():
        pytest.skip("ML-KEM-768 is not enabled")
    if "ML-DSA-65" not in oqs.get_enabled_sig_mechanisms():
        pytest.skip("ML-DSA-65 is not enabled")
    provider = PostQuantumProvider(oqs_module=oqs)
    vault = InMemoryTestVault()
    return KeyManager(provider, vault), provider, vault


def test_managed_kem_key_can_decapsulate(key_manager_components):
    manager, provider, _ = key_manager_components
    recipient = manager.create_kem_key()
    encapsulated = provider.encapsulate(recipient.public_key)
    recovered = manager.decapsulate(recipient.key_id, encapsulated.ciphertext)
    assert recovered == encapsulated.shared_secret


def test_managed_signing_key_signs(key_manager_components):
    manager, provider, _ = key_manager_components
    key = manager.create_signing_key()
    message = b"SIPP key-manager test"
    signature = manager.sign(key.key_id, message)
    assert provider.verify(message, signature, key.public_key)


def test_delete_removes_key_from_vault(key_manager_components):
    manager, _, vault = key_manager_components
    key = manager.create_signing_key()
    manager.delete_key(key.key_id)
    with pytest.raises(KeyError):
        vault.get(key.key_id)


def test_deleted_key_cannot_be_used_for_signing(key_manager_components):
    manager, _, _ = key_manager_components
    key = manager.create_signing_key()
    manager.delete_key(key.key_id)
    with pytest.raises(KeyError):
        manager.sign(key.key_id, b"message")
