# DID Digital Identity — Houston Satanic Council

by ERIK IVAN RIVERA AKA "S𖤐S" DBA "D3M13N 𖤐 CAPSULECRAFT"

## Status: UNAVAILABLE / NOT ACTIVE
No DID is live. The two `did-template-*.json` files are templates with placeholder
public keys, Erik chose .org:
- `did:web:houstonsataniccouncil.org` (chosen canonical)
- `did:web:houstonsataniccouncil.store` (alternative note only, not chosen)

Publishing a template as `/.well-known/did.json` would be a fake identity document —
never do it. The document goes live only with Erik's real public key.

## Activation (Erik, in Termux)
1. Generate an Ed25519 keypair on the phone (see `docs/key-ceremony-termux.md`).
   Private key stays on Erik's device / offline backup. Never in repo, chat, or cloud notes.
2. Put only the public key (multibase) into the chosen template, delete `_status`,
   save as `.well-known/did.json` in the org Pages repo, push with approval.
3. Verify: `curl https://<domain>/.well-known/did.json` returns the document over HTTPS;
   resolve `did:web:<domain>` in a DID resolver and confirm the key matches.
4. Only then is the DID ACTIVE and credential issuance design unblocked.
