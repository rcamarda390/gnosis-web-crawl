---
title: "Headroom Metrics — Dashboard Guide: Setup reference (cont. 2)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Headroom Metrics — Dashboard Guide: Setup reference (cont. 2)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide.md
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide-5.md
---

# Headroom Metrics — Dashboard Guide

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Headroom Metrics — Dashboard Guide: Setup reference (cont. 2).

## Setup reference (cont. 2)

Those four are enumerated with written reasons in _EGRESS_ALLOWLIST in tests/test_offline_egress_chokepoint.py, which fails the build if a new egress path appears that is neither guarded nor one of them. There is no category for "known violation": a path that can dial the internet with the flag set is a bug. A refusal reaches you as a message — a Click error on the CLI, a named "model unavailable" from a model loader, a logged line from a background poller — never as a traceback and never as a silent degradation. Enforcing the same policy at the network layer as well is still good practice; it is no longer the only thing standing between you and Headroom-initiated egress.

litellm's pricing-table refresh is refused by setting LITELLM_LOCAL_MODEL_COST_MAP=True before litellm is imported, so it holds only when Headroom is the first thing in the process to import litellm. A host that imports litellm before Headroom, such as a LiteLLM proxy loading the Headroom callback, has made that fetch already and must set the variable itself. Offline, cost and savings figures use the pricing table bundled with the installed litellm release, so a model released after it prices as unknown.

OTLP export is refused loudly: with HEADROOM_OFFLINE=1 set, HEADROOM_OTEL_METRICS_ENABLED=1 plus the default otlp_http exporter makes the proxy exit 78 at startup with an explanation, rather than quietly dropping metrics. There is no exemption for a collector that looks local — an in-cluster address is not reliably distinguishable from an internet one. For metrics under an air-gap, either scrape localhost:8787/metrics or set HEADROOM_OTEL_METRICS_EXPORTER=console, both of which stay on-box. HEADROOM_KOMPRESS_ENDPOINT and HEADROOM_LANGFUSE_ENABLED are refused the same way, for the same reason.
