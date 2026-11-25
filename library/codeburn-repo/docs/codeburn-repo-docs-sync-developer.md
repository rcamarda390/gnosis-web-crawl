---
title: "Sync — Developer Documentation"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/DEVELOPER.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Sync — Developer Documentation."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-developer-2.md
---

# Sync — Developer Documentation

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/DEVELOPER.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Sync — Developer Documentation.

Architecture, protocol, server contract, and testing for codeburn sync.

## Architecture

```
Developer machine                          Remote backend
──────────────────                         ──────────────
~/.config/codeburn/sync.json  (config)
~/.config/codeburn/.sync-token (credential)
~/.cache/codeburn/sync-ledger.json (sent-ledger)

codeburn sync push
  │
  ├─ Read config → baseUrl, clientId, issuer, tracesPath
  ├─ Read refresh token from OS store
  ├─ POST {issuer}/oauth2/token (refresh_token grant) → access_token
  ├─ Collect ParsedProviderCall[] for window
  ├─ Filter against sent-ledger (only unsent calls)
  ├─ Build OTLP/HTTP JSON payload
  ├─ POST {baseUrl}{tracesPath} with Bearer token
  ├─ On success → append deduplicationKeys to ledger
  └─ Update lastSync in config
```

## Discovery Protocol

### Server discovery document

```
GET {baseUrl}/.well-known/codeburn-export.json
```

```json
{
  "version": 1,
  "issuer": "https://cognito-idp.us-west-2.amazonaws.com/us-west-2_XXXX",
  "client_id": "70e6sgst2ju6ff9dnrmv4l1tcb",
  "scopes": ["openid", "email"],
  "traces_path": "/v1/traces",
  "max_batch_size": 1000
}
```

| Field | Required | Default | Description |
|---|---|---|---|
| version | No | 1 | Client rejects version > 1 |
| issuer | Yes | — | OIDC issuer URL. Client fetches {issuer}/.well-known/openid-configuration |
| client_id | Yes | — | OAuth client ID for this deployment |
| scopes | No | ["openid"] | Scopes to request. offline_access added dynamically if IdP supports it |
| traces_path | No | /v1/traces | Path for OTLP POST |
| max_batch_size | No | 1000 | Max spans per HTTP request |

### Why not proxy .well-known/openid-configuration?

OIDC requires the issuer claim inside the discovery doc to match the URL it was fetched from. Serving Cognito's doc from a different domain violates this constraint. The codeburn-export.json doc decouples the metrics endpoint from the identity provider.

## OIDC Authentication

### Flow: Authorization Code + PKCE

1. Client generates code_verifier (32 random bytes, base64url) and code_challenge (SHA-256 of verifier, base64url)
2. Client starts callback server on 127.0.0.1:19876 (fallback: 19877, 19878)
3. Browser opens {authorization_endpoint}?response_type=code&client_id=...&redirect_uri=http://127.0.0.1:{port}/callback&code_challenge=...&code_challenge_method=S256&state=...&scope=...
4. User logs in at IdP → IdP redirects to http://127.0.0.1:{port}/callback?code=...&state=...
5. Callback server validates state, extracts code
6. Client POSTs to {token_endpoint} with grant_type=authorization_code, code, code_verifier, redirect_uri, client_id
7. IdP returns access_token + refresh_token

### Fixed ports

Cognito (and Okta) do exact string comparison on callback URLs. Ephemeral ports fail. We register three fixed ports: 19876, 19877, 19878. The client tries in order, falling back if a port is in use.

RFC 8252 recommends 127.0.0.1 (IP literal) over localhost to avoid IPv6 ::1 resolution.

### Token refresh

On every sync push:
1. Read refresh token from OS store
2. POST {token_endpoint} with grant_type=refresh_token
3. Store whatever refresh token the server returns (handles rotation transparently)
4. On invalid_grant → stop, prompt user to re-run sync setup

### Scope resolution

- Request scopes from codeburn-export.json
- Add offline_access only if scopes_supported in OIDC discovery includes it
- Cognito rejects offline_access as invalid_scope — it issues refresh tokens without it

## Credential Storage

| Platform | Method | Implementation |
|---|---|---|
| macOS | Keychain | security add-generic-password / find-generic-password |
| Linux | libsecret | secret-tool store / secret-tool lookup |
| Windows | DPAPI | PowerShell ConvertTo-SecureString / ConvertFrom-SecureString |
| Fallback | File | ~/.config/codeburn/.sync-token with 0600 permissions |

No native modules (keytar is archived). Shell out to OS CLIs. Fallback reported honestly in sync status.

## OTLP Encoding

Strict protobuf-JSON mapping of ExportTraceServiceRequest. lowerCamelCase fields, hex-encoded IDs, integer enums.
