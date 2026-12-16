---
title: "On-Premise Deployment: Troubleshooting"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/on-premise.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use On-Premise Deployment: Troubleshooting."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-on-premise.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-on-premise-3.md
---

# On-Premise Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/on-premise.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use On-Premise Deployment: Troubleshooting.

## Troubleshooting

### ImagePullBackOff Errors

```bash theme={null}
# Check pod events
kubectl describe pod -l app=bifrost -n bifrost

# Common issues:
# - "unauthorized": Invalid credentials - check username/password
# - "not found": Wrong repository path - verify with Bifrost team
# - "connection refused": Network issue - check firewall rules
```

### Network Connectivity

```bash theme={null}
# Test DNS resolution
nslookup REGION-docker.pkg.dev

# Test HTTPS connectivity
curl -v https://REGION-docker.pkg.dev/v2/

# Required outbound access:
# - REGION-docker.pkg.dev:443
# - oauth2.googleapis.com:443 (for token refresh)
```

### Credential Issues

```bash theme={null}
# Verify JSON key format
cat bifrost-credentials.json | jq .

# Check key hasn't expired
cat bifrost-credentials.json | jq '.private_key_id'

# Contact Bifrost team if credentials are invalid
```

## Security Best Practices

1. Store credentials securely: Use a secrets manager (Vault, AWS Secrets Manager) for credential storage
2. Limit access: Only grant imagePullSecret access to required namespaces
3. Rotate regularly: Request credential rotation from Bifrost team periodically
4. Audit access: Monitor image pull logs for unauthorized access attempts
5. Network isolation: Restrict outbound access to only required registry endpoints

## Next Steps

* Configure [Bifrost settings](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md) for your use case
* Set up [observability](by-subject/bifrost/features/bifrost-features-observability-default.md) for monitoring
* Enable [clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) for high availability
