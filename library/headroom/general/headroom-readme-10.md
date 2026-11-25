---
title: "headroom README: Install (cont. 3)"
category: general
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use headroom README: Install (cont. 3)."
relates_to:
  - by-subject/headroom/general/headroom-readme.md
  - by-subject/headroom/general/headroom-readme-9.md
  - by-subject/headroom/general/headroom-readme-11.md
---

# headroom README

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/README.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use headroom README: Install (cont. 3).

## Install (cont. 3)

```bash
brew install onnxruntime
ORT_STRATEGY=system \
ORT_LIB_LOCATION="$(brew --prefix onnxruntime)/lib" \
ORT_PREFER_DYNAMIC_LINK=1 \
  pip install "headroom-ai[all]"

# ORT is dlopen'd at runtime too:
export ORT_DYLIB_PATH="$(brew --prefix onnxruntime)/lib/libonnxruntime.dylib"
```

ORT_LIB_LOCATION must point at lib/, not the bare prefix, and
ORT_PREFER_DYNAMIC_LINK=1 is required — without it ORT_STRATEGY=system still
attempts static linking, which the Homebrew keg does not provide.

"Basic Constraints of CA cert not marked critical" only occurs with
HEADROOM_CERT_STORE=bundled (the OS store verifies these roots fine). If TLS
fails with:

```
[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed:
Basic Constraints of CA cert not marked critical
```

then the corporate CA *is* found and trusted, and adding it to a CA bundle
changes nothing. Python 3.13 with OpenSSL 3.x enables VERIFY_X509_STRICT by
default, which enforces RFC 5280 §4.2.1.9: a CA cert's basicConstraints must be
marked critical. Inspection roots such as Zscaler set CA:TRUE without the
critical bit, so the chain is rejected.

HEADROOM_TLS_STRICT=0 clears only the strict flag, from every TLS context
Headroom controls — the proxy's httpx upstream client and the
urllib3/huggingface_hub path used for model downloads. Chain validation,
signature, expiry and hostname checks all stay on.

```bash
HEADROOM_TLS_STRICT=0 headroom proxy --port 8787
```

The Rust core's downloads use rustls with Mozilla's roots and are unaffected by
HEADROOM_TLS_STRICT and the CA variables; pre-provision ONNX Runtime with
ORT_STRATEGY=system and models via HF_ENDPOINT as above.

</details>

## headroom learn

<div align="center">
  <img src="https://raw.githubusercontent.com/headroomlabs-ai/headroom/main/headroom_learn.gif" alt="headroom learn mining failed sessions and writing corrections" width="720">
</div>

headroom learn mines failed sessions and writes corrections to
CLAUDE.local.md (default, gitignored; use --target CLAUDE.md for the shared
team file), AGENTS.md or GEMINI.md.
→ [Failure learning](https://docs.headroomlabs.ai/docs/failure-learning)

## Telemetry

An anonymous beacon is on by default. It reports how compression behaved:
ratios, counters, provider and model IDs, OS and architecture. It never sends
prompts, completions, code or file paths. It exists so we can see when a release
regresses a compression ratio across real workloads rather than only our own test
corpus.

Turn it off with HEADROOM_BEACON=off, HEADROOM_TELEMETRY=off, the
DO_NOT_TRACK=1 convention, or HEADROOM_OFFLINE=1. The full field list is in
[the proxy docs](https://docs.headroomlabs.ai/docs/proxy).

## Headroom for teams

Not seeing the savings you want? Headroom OSS is a framework. It was built to show
what's possible on one developer's laptop, so it saves less than it could. We are
building bigger savings for teams and enterprises in Headroom Enterprise, which adds:

- More cost savings
- Tokens secured
- On premise deployment
- Deep attribution
- And many more features

If you're a team or an enterprise, talk to us:
[hello@headroomlabs.ai](mailto:hello@headroomlabs.ai) · [headroomlabs.ai](https://headroomlabs.ai)

Everything in this repo stays open source under Apache 2.0.
