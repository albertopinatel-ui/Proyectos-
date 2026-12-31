# SIPP Key Manager

Coordinates key lifecycle operations while keeping private-key material behind a KeyVault interface.

## Implemented orchestration
- Generate ML-KEM key pairs and store private keys through the vault interface.
- Generate ML-DSA key pairs and store private keys through the vault interface.
- Return public-key metadata and opaque key identifiers.
- Retrieve private material only transiently for decapsulation or signing.
- Request key deletion through the vault contract.

## Vault integration requirement
No production vault backend is included. Before handling real secrets, integrate an approved KMS/HSM or equivalent service with authentication, authorization, audit trails, backup/recovery, rotation, and deletion semantics. The vault must enforce purpose separation and least privilege. Do not implement a file-based or database-backed plaintext fallback.

## Limitations
- This prototype does not provide authorization, tenant isolation, rotation scheduling, certificate management, or durable metadata storage.
- Deletion semantics depend on the vault implementation and may not guarantee physical erasure of all backups.
- Do not use with real or sensitive data; the underlying liboqs integration is for prototyping and evaluation.
