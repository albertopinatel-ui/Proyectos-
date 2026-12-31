"""Contract for authentication providers; no credential handling is implemented here."""

from typing import Protocol

from .models import VerificationResult


class AuthenticationVerifier(Protocol):
    """Adapter contract for a vetted identity provider or signature verifier."""

    def verify(self, assertion: str) -> VerificationResult:
        """Validate an external assertion and return a trusted identity.

        Implementations must validate issuer, audience, expiry, signature,
        algorithm policy, and revocation/status where applicable. They must
        never trust client-supplied roles without a trusted issuer.
        """
        ...
