"""Key-manager contract tests with a test-only fake backend."""
import pytest

from key_manager import KeyManager
from key_manager.backend import ManagedPublicKey


class FakeBackend:
    def __init__(self):
        self.keys = {}
        self.counter = 0

    def _create(self, purpose, algorithm):
        self.counter += 1
        key_id = f"test-key-{self.counter}"
        self.keys[key_id] = purpose
        return ManagedPublicKey(key_id, purpose, algorithm, f"public-{key_id}".encode())

    def create_kem_key(self, algorithm):
        return self._create("kem", algorithm)

    def create_signing_key(self, algorithm):
        return self._create("signing", algorithm)

    def decapsulate(self, key_id, ciphertext):
        if self.keys.get(key_id) != "kem":
            raise KeyError(key_id)
        return b"test-shared-secret"

    def sign(self, key_id, message):
        if self.keys.get(key_id) != "signing":
            raise KeyError(key_id)
        return b"test-signature"

    def delete_key(self, key_id):
        del self.keys[key_id]


@pytest.fixture
def manager():
    backend = FakeBackend()
    return KeyManager(backend), backend


def test_key_manager_returns_public_metadata_only(manager):
    key_manager, _ = manager
    key = key_manager.create_signing_key("TEST-SIG")
    assert key.purpose == "signing"
    assert key.public_key
    assert not hasattr(key, "private_key")


def test_signing_is_delegated_to_backend(manager):
    key_manager, _ = manager
    key = key_manager.create_signing_key("TEST-SIG")
    assert key_manager.sign(key.key_id, b"message") == b"test-signature"


def test_decapsulation_is_delegated_to_backend(manager):
    key_manager, _ = manager
    key = key_manager.create_kem_key("TEST-KEM")
    assert key_manager.decapsulate(key.key_id, b"ciphertext") == b"test-shared-secret"


def test_deleted_key_cannot_be_used(manager):
    key_manager, _ = manager
    key = key_manager.create_signing_key("TEST-SIG")
    key_manager.delete_key(key.key_id)
    with pytest.raises(KeyError):
        key_manager.sign(key.key_id, b"message")
