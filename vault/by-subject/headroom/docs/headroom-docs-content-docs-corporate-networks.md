---
title: "Corporate Networks (Zscaler, Netskope, TLS Inspection)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/corporate-networks.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Corporate Networks (Zscaler, Netskope, TLS Inspection)."
relates_to: ["headroom-docs-content-docs-corporate-networks-2"]
---

# Corporate Networks (Zscaler, Netskope, TLS Inspection)

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/corporate-networks.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Corporate Networks (Zscaler, Netskope, TLS Inspection).

Many companies route laptop traffic through a gateway that **inspects TLS**: it opens each HTTPS connection, checks it, and re-signs it with the company's own root certificate. IT installs that root in the operating system's certificate store, which is why browsers, `curl` and Claude Code keep working.

Headroom verifies upstream certificates against the **same OS certificate store** (macOS Keychain, Windows certificate store, the system bundle on Linux), plus the public roots bundled with Python. On a managed machine this usually needs no configuration.

## Quick check

```bash
headroom doctor --network
```

For each endpoint Headroom uses, this prints who signed the certificate the network presented (for example `Zscaler Intermediate Root CA`), whether Headroom trusts it, and whether a gateway block page was returned instead of the service. If anything fails, the last row is a short request you can send to IT as-is.

Add `--network-url https://your-gateway.example.com/v1/models` to test a custom upstream too.

## If a certificate is still not trusted

The error Claude Code (or Codex) shows will read like:

> Headroom could not verify the TLS certificate for api.anthropic.com (unable to get local issuer certificate). The certificate was issued by 'O=Zscaler Inc., CN=Zscaler Intermediate Root CA': Zscaler is inspecting this connection. ...

Pick one fix:

1. **Ask IT to deploy the root to the OS certificate store.** This is the normal setup for Zscaler Client Connector ("Install Zscaler SSL Certificate") and most MDM profiles. Nothing else to change.
2. **Point Headroom at the root as a file.** Export it (your browser's certificate viewer, or IT) as PEM and set:

   ```bash
   export HEADROOM_CA_BUNDLE=/path/to/company-root.pem
   ```

   `HEADROOM_CA_BUNDLE` and `NODE_EXTRA_CA_CERTS` are **added** to the trusted set. If you already set `NODE_EXTRA_CA_CERTS` for Claude Code, Headroom picks it up.
3. **Ask IT to exempt the provider domains from TLS inspection** (see the list below).

<Callout type="warn" title="Don't disable verification">
Never turn certificate checking off to get past this. Headroom has no switch for that on purpose.
</Callout>

## Trust settings

| Env var | Default | Effect |
|---|---|---|
| `HEADROOM_CERT_STORE` | `system,bundled` | Where trusted roots come from: `system` = OS certificate store, `bundled` = certifi's public roots. Set `bundled` to go back to the previous behavior (public roots only). Mirrors Claude Code's `CLAUDE_CODE_CERT_STORE`. |
| `HEADROOM_CA_BUNDLE` | unset | Extra PEM roots, added to the above. |
| `NODE_EXTRA_CA_CERTS` | unset | Same as `HEADROOM_CA_BUNDLE` (shared with Claude Code). |
| `SSL_CERT_FILE` / `REQUESTS_CA_BUNDLE` | unset | **Replace** every other source: only this bundle is trusted. Use only if the bundle is complete. |
| `HEADROOM_TLS_STRICT` | strict | `0` relaxes OpenSSL's RFC 5280 strict checks on the bundled path. Not needed with the OS store; kept for `HEADROOM_CERT_STORE=bundled`. |

The same policy covers the proxy's HTTP and WebSocket upstreams, GitHub Copilot sign-in, and model and tokenizer downloads made from Python. The Rust proxy binary (`headroom-proxy`, used in the Docker image) trusts Mozilla's roots plus the OS store for all upstreams, and adds `HEADROOM_CA_BUNDLE` / `NODE_EXTRA_CA_CERTS` for HTTP upstreams.

One gap remains: the embedding model that the Rust core fetches for relevance scoring still trusts Mozilla's roots only. Behind inspection that download fails and Headroom falls back to BM25 scoring; use `HF_ENDPOINT` (below) or pre-populate the cache to keep embeddings.

In a container there is usually no corporate root in the OS store: mount it and set `HEADROOM_CA_BUNDLE`.
