# Key Ceremony, Rotation & Recovery — Erik in Termux

by ERIK IVAN RIVERA AKA "S𖤐S" DBA "D3M13N 𖤐 CAPSULECRAFT"

Private keys are generated and custodied by Erik only. Never paste a private key
into chat, a repo, or a cloud note. Anyone asking for it is not Erik's agent.

## Generate (one-time, on the phone)
Use a maintained Ed25519 tool available in Termux, e.g. OpenSSH:
`ssh-keygen -t ed25519 -f ~/hsc-did-key -C "hsc-did"` then convert the public key
to multibase for the DID document, or use a DID tool Erik chooses. Set a passphrase.
Back up the private key offline (paper/steel or encrypted offline copy) in two places.

## Publish
Public key only → chosen template → `.well-known/did.json` → push → verify HTTPS + resolver.

## Rotate (planned, e.g. yearly or on suspicion)
1. Generate key-2. 2. Publish DID document with BOTH keys (auth/assertion on key-2,
key-1 retained for verification of old credentials). 3. After overlap period, remove key-1.
4. Record rotation in Git history + council log with date and reason class.

## Recover (key lost / device lost)
- If backup exists: restore on new device, rotate immediately (lost device = suspect key).
- If no backup and no second key in the document: the DID cannot sign; publish a new
  DID document with a new key only if domain control is intact, and treat prior
  credentials as needing re-issuance. Domain control is the recovery root for did:web —
  protect the IONOS account and registrar lock accordingly.
- Pre-register a second verification method (backup key, offline) at activation to
  make recovery a rotation instead of a reset.
