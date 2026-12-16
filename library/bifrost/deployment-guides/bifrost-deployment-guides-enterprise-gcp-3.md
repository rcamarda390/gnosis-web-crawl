---
title: "GCP Deployment: Service Account Impersonation"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/gcp.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use GCP Deployment: Service Account Impersonation."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-gcp.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-gcp-2.md
---

# GCP Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/gcp.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GCP Deployment: Service Account Impersonation.

## Service Account Impersonation

For cross-project deployments or when you need to use an existing service account:

### Configure Impersonation

```bash theme={null}
# Grant impersonation permission
gcloud iam service-accounts add-iam-policy-binding \
  BIFROST_PROVIDED_SA@BIFROST_PROJECT.iam.gserviceaccount.com \
  --role=roles/iam.serviceAccountTokenCreator \
  --member="serviceAccount:bifrost-pull-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com"
```

### Token Refresh with Impersonation

Update the CronJob to use impersonation:

```yaml theme={null}
args:
- |
  set -e

  # Get access token by impersonating the Bifrost SA
  TOKEN=$(gcloud auth print-access-token \
    --impersonate-service-account=BIFROST_PROVIDED_SA@BIFROST_PROJECT.iam.gserviceaccount.com)

  kubectl delete secret ar-pull-secret --ignore-not-found -n bifrost
  kubectl create secret docker-registry ar-pull-secret \
    --docker-server=REGION-docker.pkg.dev \
    --docker-username=oauth2accesstoken \
    --docker-password="$TOKEN" \
    -n bifrost
```

## Service Account Key (Legacy)

> [!WARNING]
>
> Service account keys are not recommended for production. Use Workload Identity instead.

For environments that cannot use Workload Identity:

```bash theme={null}
# Create key (provided by Bifrost team)
# Store key securely

# Create imagePullSecret
kubectl create secret docker-registry ar-pull-secret \
  --docker-server=REGION-docker.pkg.dev \
  --docker-username=_json_key \
  --docker-password="$(cat sa-key.json)" \
  -n bifrost
```

## Verifying Access

### Test Artifact Registry Authentication

```bash theme={null}
# Configure docker for Artifact Registry
gcloud auth configure-docker REGION-docker.pkg.dev

# Pull test (requires impersonation or direct access)
docker pull REGION-docker.pkg.dev/BIFROST_PROJECT/YOUR_HUB_SLUG/bifrost:latest
```

### Verify Workload Identity Configuration

```bash theme={null}
# Check ServiceAccount annotation
kubectl get sa bifrost-sa -n bifrost -o yaml

# Verify pod can authenticate
kubectl exec -it deployment/bifrost -n bifrost -- \
  gcloud auth print-access-token

# Check token refresh CronJob
kubectl get cronjob refresh-ar-secret -n bifrost
kubectl get jobs -n bifrost
```

## Troubleshooting

### ImagePullBackOff Errors

1. Check imagePullSecret exists: kubectl get secret ar-pull-secret -n bifrost
2. Verify token is valid: Check if CronJob ran successfully
3. Check Workload Identity binding: Ensure GCP SA is bound to K8s SA

```bash theme={null}
# Check pod events
kubectl describe pod -l app=bifrost -n bifrost

# Manually refresh token
kubectl create job --from=cronjob/refresh-ar-secret manual-refresh -n bifrost
```

### Workload Identity Issues

```bash theme={null}
# Verify Workload Identity pool
gcloud container clusters describe YOUR_CLUSTER_NAME \
  --region=YOUR_REGION \
  --format="value(workloadIdentityConfig.workloadPool)"

# Check IAM binding
gcloud iam service-accounts get-iam-policy \
  bifrost-pull-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com
```

### Token Expiration

If pods fail to pull images after 60 minutes:

1. Verify CronJob is running: kubectl get cronjob -n bifrost
2. Check CronJob logs: kubectl logs -l job-name=refresh-ar-secret -n bifrost
3. Manually trigger refresh: kubectl create job --from=cronjob/refresh-ar-secret manual-refresh -n bifrost

## Next Steps

* Configure [Bifrost settings](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md) for your use case
* Set up [observability](by-subject/bifrost/features/bifrost-features-observability-default.md) for monitoring
* Enable [clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) for high availability
