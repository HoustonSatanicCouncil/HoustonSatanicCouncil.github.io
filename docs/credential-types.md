# Verifiable Credential Types (design only — issuance UNAVAILABLE)

by ERIK IVAN RIVERA AKA "S𖤐S" DBA "D3M13N 𖤐 CAPSULECRAFT"

Issuer (once active): the council DID (`did:web:<chosen-domain>`).
Format direction: W3C Verifiable Credentials, Ed25519 signatures, holder wallet custody.
No credential is issued until issuer keys exist and Erik approves issuer setup.

| Type | Subject | Claims (minimal) | Expiry | Revocation |
|---|---|---|---|---|
| CouncilRoleCredential | member DID | seat name, term start/end | term end | status list entry |
| CouncilMembershipCredential | member DID | membership class, joined date | 1 year, renewable | status list entry |
| NodeOperatorCredential | node DID | node role, public endpoint (optional, consented) | 1 year | status list entry |
| ConsentReceiptCredential | member DID | scope consented, timestamp, revocation route | until withdrawn | holder withdrawal |

Rules: minimal disclosure (no legal name/DOB/address in credentials by default),
consent before issuance, withdrawal = revocation + purge of held material,
revocation publishes status only, never personal data. Membership credentials
exist only when membership opens (Erik's decision; currently NOT open).
