import pytest

from authentication.models import Identity, VerificationResult
from authentication.policy import AuthorizationPolicy


def test_allows_explicit_permission_for_active_role():
    policy = AuthorizationPolicy({"operator": {"keys:rotate", "audit:read"}})
    identity = Identity("user-1", frozenset({"operator"}))
    assert policy.is_allowed(identity, "keys:rotate")


def test_denies_unknown_permission_by_default():
    policy = AuthorizationPolicy({"operator": {"audit:read"}})
    identity = Identity("user-1", frozenset({"operator"}))
    assert not policy.is_allowed(identity, "admin:delete")


def test_denies_missing_or_inactive_identity():
    policy = AuthorizationPolicy({"operator": {"audit:read"}})
    assert not policy.is_allowed(None, "audit:read")
    assert not policy.is_allowed(Identity("user-2", frozenset({"operator"}), active=False), "audit:read")


def test_require_raises_when_permission_is_missing():
    policy = AuthorizationPolicy({})
    with pytest.raises(PermissionError, match="access denied"):
        policy.require(Identity("user-3"), "system:configure")


def test_verification_result_requires_identity_on_success():
    with pytest.raises(ValueError):
        VerificationResult(authenticated=True)


@pytest.mark.parametrize("permission", ["", "   ", None, 7])
def test_denies_empty_or_non_string_permission(permission):
    policy = AuthorizationPolicy({"operator": {"audit:read"}})
    identity = Identity("user-4", frozenset({"operator"}))
    assert not policy.is_allowed(identity, permission)


def test_rejects_blank_role_names_in_policy():
    with pytest.raises(ValueError, match="role names"):
        AuthorizationPolicy({" ": {"audit:read"}})


def test_rejects_blank_permission_names_in_policy():
    with pytest.raises(ValueError, match="permission names"):
        AuthorizationPolicy({"operator": {" "}})
