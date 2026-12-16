---
title: "AWS Deployment: Troubleshooting"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/aws.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use AWS Deployment: Troubleshooting."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-aws.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-aws-2.md
---

# AWS Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/aws.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Deployment: Troubleshooting.

## Troubleshooting

### ImagePullBackOff Errors

1. Check IAM Role trust policy: Ensure the OIDC provider and ServiceAccount match
2. Verify ECR permissions: Confirm the role has ecr:BatchGetImage permission
3. Check allowlisting: Ensure your role ARN is allowlisted by Bifrost team

```bash theme={null}
# Check pod events
kubectl describe pod -l app=bifrost -n bifrost

# Check IRSA token
kubectl exec -it deployment/bifrost -n bifrost -- \
  cat /var/run/secrets/eks.amazonaws.com/serviceaccount/token
```

### Authentication Errors

```bash theme={null}
# Verify OIDC provider is configured
aws iam list-open-id-connect-providers

# Check role assumption
aws sts assume-role-with-web-identity \
  --role-arn arn:aws:iam::YOUR_ACCOUNT_ID:role/BifrostECRPullRole \
  --role-session-name test \
  --web-identity-token file:///path/to/token
```

## Next Steps

* Configure [Bifrost settings](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md) for your use case
* Set up [observability](by-subject/bifrost/features/bifrost-features-observability-default.md) for monitoring
* Enable [clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) for high availability
