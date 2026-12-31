# SIPP Crypto Engine — initial adapter

This component delegates ML-KEM-768 and ML-DSA-65 operations to the Open Quantum Safe liboqs-python bindings. It does not implement cryptographic primitives itself.

## Scope
- ML-KEM-768 key generation, encapsulation and decapsulation.
- ML-DSA-65 key generation, signing and verification.
- Explicit algorithm availability checks.
- Integration tests for shared-secret agreement and signature verification.

## Development setup
From Propuestas/SIPP, use Python 3.10 or newer:

    python -m pip install -e ".[test]"
    python -m pytest

liboqs-python may need to build the matching native liboqs library. Consult upstream setup instructions for platform prerequisites.

## Important security limitations
- liboqs is intended for prototyping and evaluation, not as a production-ready security library. Do not use this adapter to protect real or sensitive data.
- Never commit private keys, shared secrets, seeds, or credentials.
- This adapter does not provide persistent key storage, certificate handling, transport security, key derivation, or authenticated application protocols.
- A KEM establishes a shared secret; it does not encrypt application messages. A separately designed and reviewed protocol is required for that.
- Production use requires a separately selected and assessed implementation, interoperability testing, threat modeling, and independent security review.

## Upstream references
- Open Quantum Safe liboqs-python: https://github.com/open-quantum-safe/liboqs-python
- NIST FIPS 203 (ML-KEM): https://csrc.nist.gov/pubs/fips/203/final
- NIST FIPS 204 (ML-DSA): https://csrc.nist.gov/pubs/fips/204/final
