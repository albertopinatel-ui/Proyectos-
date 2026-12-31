# SIPP Key Manager

The key manager depends on the provider-neutral `KeyBackend` contract.
Application services receive opaque key identifiers and public-key metadata;
private-key bytes are not returned by the manager API.

## Backend contract

`key_manager/backend.py` defines operations for key creation, signing,
decapsulation, and deletion. A production adapter must map opaque IDs to
non-exportable key objects in a selected KMS/HSM and perform operations inside
that boundary.

## Prototype adapter

`LibOQSExportableBackend` preserves research functionality. It uses liboqs
and a supplied vault, but private key bytes pass through the SIPP process.
It is development-only and is not a KMS/HSM integration. Never use it with
real or sensitive data.

## Production adapter requirements

A real adapter must document and enforce non-exportable keys, supported
algorithm mapping, least-privilege service identity, audit trails, tenant and
purpose isolation, rotation, versioning, revocation, recovery, deletion
semantics, availability, and compliance evidence.

No provider credentials, endpoint, SDK, or production backend are configured.
Compatibility with ML-KEM and ML-DSA must be verified for the chosen provider.
The abstract contract alone does not close AUD-001 or make SIPP production
ready.
