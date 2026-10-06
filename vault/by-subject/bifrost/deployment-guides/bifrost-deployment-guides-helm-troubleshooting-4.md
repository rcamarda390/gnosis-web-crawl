---
title: "Troubleshooting: Useful Diagnostic Commands"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/troubleshooting.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Troubleshooting: Useful Diagnostic Commands."
relates_to: ["bifrost-deployment-guides-helm-troubleshooting", "bifrost-deployment-guides-helm-troubleshooting-3"]
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/deployment-guides/helm/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshooting: Useful Diagnostic Commands.

## Useful Diagnostic Commands

```bash theme={null}
# Full state dump for a support ticket
kubectl get all -l app.kubernetes.io/instance=bifrost
kubectl describe pod -l app.kubernetes.io/name=bifrost > pod-describe.txt
kubectl logs -l app.kubernetes.io/name=bifrost --tail=200 > pod-logs.txt

# View the full rendered config.json
kubectl get configmap bifrost-config -o jsonpath='{.data.config\.json}' | jq .

# Check current Helm values (shows all overrides)
helm get values bifrost

# Check Helm release status
helm status bifrost

# View Helm release history
helm history bifrost
```

***

## Still Stuck?

* [GitHub Issues](https://github.com/maximhq/bifrost/issues) - search existing issues or open a new one
* [Enterprise Support](mailto:support@getmaxim.ai) - for enterprise customers with SLA

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
