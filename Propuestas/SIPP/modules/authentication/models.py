"""Small, secret-free data models for identity verification."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Identity:
    """An authenticated principal with trusted, server-assigned roles."""

    subject: str
    roles: frozenset[str] = field(default_factory=frozenset)
    active: bool = True

    def __post_init__(self) -> None:
        if not self.subject or not self.subject.strip():
            raise ValueError("subject must be a non-empty identifier")
        if any(not role or not role.strip() for role in self.roles):
            raise ValueError("roles must contain non-empty names")


@dataclass(frozen=True)
class VerificationResult:
    """Result returned by an external authentication verifier."""

    authenticated: bool
    identity: Identity | None = None
    reason: str = ""

    def __post_init__(self) -> None:
        if self.authenticated and self.identity is None:
            raise ValueError("an authenticated result must include an identity")
        if not self.authenticated and self.identity is not None:
            raise ValueError("a failed result must not include an identity")
