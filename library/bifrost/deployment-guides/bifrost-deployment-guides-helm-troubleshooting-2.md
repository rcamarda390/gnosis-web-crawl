---
title: "Troubleshooting: Database Connection Issues"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Troubleshooting: Database Connection Issues."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-troubleshooting.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-troubleshooting-3.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/deployment-guides/helm/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: Database Connection Issues.

## Database Connection Issues

### Embedded PostgreSQL

```bash theme={null}
# Check if the PostgreSQL pod is running
kubectl get pods -l app.kubernetes.io/name=bifrost-postgresql

# Connect directly to inspect the database
kubectl exec -it deployment/bifrost-postgresql -- psql -U bifrost -d bifrost

# Test connectivity from the Bifrost pod
kubectl exec -it deployment/bifrost -- nc -zv bifrost-postgresql 5432

# Check PostgreSQL logs
kubectl logs deployment/bifrost-postgresql --tail=50
```

### External PostgreSQL

```bash theme={null}
# Test connectivity from within the cluster
kubectl run pg-test --image=postgres:16-alpine --rm -it --restart=Never -- \
  psql "host=your-db-host dbname=bifrost user=bifrost sslmode=require"

# Verify the secret value is correct
kubectl get secret postgres-credentials -o jsonpath='{.data.password}' | base64 -d

# Check that the external host/port is reachable
kubectl exec -it deployment/bifrost -- nc -zv your-db-host 5432
```

Common causes:

* sslMode: disable when the database requires SSL - set sslMode: require
* Password in secret doesn't match the database user
* Network policy blocking pod → database traffic
* Database not UTF8 encoded (see [PostgreSQL UTF8 Requirement](https://docs.getbifrost.ai/quickstart/gateway/setting-up.md#postgresql-utf8-requirement))

```bash theme={null}
# Fix: update the secret and restart
kubectl create secret generic postgres-credentials \
  --from-literal=password='correct-password' \
  --dry-run=client -o yaml | kubectl apply -f -

kubectl rollout restart deployment/bifrost
```

## Ingress Not Working

```bash theme={null}
# Check ingress resource status
kubectl describe ingress bifrost

# Check if the ingress controller is running
kubectl get pods -n ingress-nginx -l app.kubernetes.io/name=ingress-nginx

# View ingress controller logs for routing errors
kubectl logs -n ingress-nginx -l app.kubernetes.io/name=ingress-nginx --tail=50

# Verify DNS resolves to the correct load balancer IP
nslookup bifrost.yourdomain.com
kubectl get ingress bifrost -o jsonpath='{.status.loadBalancer.ingress[0].ip}'

# Test without TLS first
curl -v http://bifrost.yourdomain.com/health
```

Common causes:

* ingress.className not set or set to a class not installed in the cluster
* TLS certificate not issued yet (cert-manager can take up to 60 seconds)
* Service port mismatch - Bifrost listens on 8080 by default

```bash theme={null}
# Check cert-manager certificate status
kubectl get certificate -l app.kubernetes.io/instance=bifrost
kubectl describe certificate bifrost-tls
```

## Secret and Credential Issues

### Provider API key not resolving

If Bifrost logs show env.OPENAI_API_KEY: not set or similar:

```bash theme={null}
# Check the env var is present in the running pod
kubectl exec -it deployment/bifrost -- env | grep OPENAI

# Verify the providerSecrets secret exists with the right key
kubectl get secret provider-api-keys -o yaml

# Check the providerSecrets configuration rendered correctly
kubectl get configmap bifrost-config -o yaml | grep -A5 providers
```

### Encryption key issues

```bash theme={null}
# Verify the secret exists and contains the right key name
kubectl get secret bifrost-encryption -o yaml

# Check the exact key name matches encryptionKeySecret.key in values
# Default key name is "encryption-key" - if you used "key", set:
#   bifrost.encryptionKeySecret.key: "key"
```
