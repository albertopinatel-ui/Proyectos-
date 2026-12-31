"""Deny-by-default role-based authorization."""

from collections.abc import Mapping, Set

from .models import Identity


class AuthorizationPolicy:
    """Evaluate permissions using an explicit role-to-permission mapping."""

    def __init__(self, role_permissions: Mapping[str, Set[str]]) -> None:
        self._role_permissions = {
            role: frozenset(permissions)
            for role, permissions in role_permissions.items()
        }

    def is_allowed(self, identity: Identity | None, permission: str) -> bool:
        """Return False unless an active identity has the requested permission."""
        if identity is None or not identity.active or not permission:
            return False

        return any(
            permission in self._role_permissions.get(role, frozenset())
            for role in identity.roles
        )

    def require(self, identity: Identity | None, permission: str) -> None:
        """Raise PermissionError when the requested action is not authorized."""
        if not self.is_allowed(identity, permission):
            raise PermissionError("access denied")
