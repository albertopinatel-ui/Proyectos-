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


def test_liboqs_adapter_keeps_private_bytes_in_vault_only():
    from crypto_engine.provider import KeyPair
    from key_manager.liboqs_backend import LibOQSExportableBackend

    class ProviderStub:
        kem_algorithm = "TEST-KEM"
        signature_algorithm = "TEST-SIG"

        def generate_kem_keypair(self):
            return KeyPair(b"kem-public", b"kem-private")

        def generate_signature_keypair(self):
            return KeyPair(b"sig-public", b"sig-private")

        def decapsulate(self, ciphertext, private_key):
            assert private_key == b"kem-private"
            return b"shared"

        def sign(self, message, private_key):
            assert private_key == b"sig-private"
            return b"signed"

    class VaultStub:
        def __init__(self):
            self.values = {}

        def put(self, key_id, value):
            self.values[key_id] = value

        def get(self, key_id):
            return self.values[key_id]

        def delete(self, key_id):
            del self.values[key_id]

    vault = VaultStub()
    backend = LibOQSExportableBackend(ProviderStub(), vault)

    kem = backend.create_kem_key("TEST-KEM")
    signing = backend.create_signing_key("TEST-SIG")

    assert kem.public_key == b"kem-public"
    assert signing.public_key == b"sig-public"
    assert kem.key_id in vault.values
    assert signing.key_id in vault.values
    assert not hasattr(kem, "private_key")
    assert not hasattr(signing, "private_key")
    assert backend.decapsulate(kem.key_id, b"ciphertext") == b"shared"
    assert backend.sign(signing.key_id, b"message") == b"signed"

    backend.delete_key(kem.key_id)
    with pytest.raises(KeyError):
        backend.decapsulate(kem.key_id, b"ciphertext")


def test_liboqs_adapter_rejects_algorithm_mismatch():
    from crypto_engine.provider import KeyPair
    from key_manager.liboqs_backend import LibOQSExportableBackend

    class ProviderStub:
        kem_algorithm = "TEST-KEM"
        signature_algorithm = "TEST-SIG"

    class VaultStub:
        def put(self, key_id, value):
            raise AssertionError("vault must not be touched for invalid algorithm")

    backend = LibOQSExportableBackend(ProviderStub(), VaultStub())
    with pytest.raises(ValueError):
        backend.create_kem_key("OTHER-KEM")
    with pytest.raises(ValueError):
        backend.create_signing_key("OTHER-SIG")
