"""Deny-by-default role-based authorization."""

from collections.abc import Mapping, Set

from .models import Identity


class AuthorizationPolicy:
    """Evaluate permissions using an explicit role-to-permission mapping."""

    def __init__(self, role_permissions: Mapping[str, Set[str]]) -> None:
        normalized: dict[str, frozenset[str]] = {}
        for role, permissions in role_permissions.items():
            if not isinstance(role, str) or not role.strip():
                raise ValueError("role names must be non-empty strings")
            if isinstance(permissions, str):
                raise TypeError("permissions for each role must be a collection")
            normalized_permissions = frozenset(permissions)
            if any(not isinstance(permission, str) or not permission.strip()
                   for permission in normalized_permissions):
                raise ValueError("permission names must be non-empty strings")
            normalized[role] = normalized_permissions
        self._role_permissions = normalized

    def is_allowed(self, identity: Identity | None, permission: str) -> bool:
        """Return False unless an active identity has the requested permission."""
        if (identity is None or not identity.active
                or not isinstance(permission, str) or not permission.strip()):
            return False
        return any(permission in self._role_permissions.get(role, frozenset())
                   for role in identity.roles)

    def require(self, identity: Identity | None, permission: str) -> None:
        """Raise PermissionError when the requested action is not authorized."""
        if not self.is_allowed(identity, permission):
            raise PermissionError("access denied")
