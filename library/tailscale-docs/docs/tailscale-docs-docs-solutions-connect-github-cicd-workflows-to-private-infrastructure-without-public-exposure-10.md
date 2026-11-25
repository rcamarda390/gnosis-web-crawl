---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 7: Extend, monitor, and optimize "
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 7: Extend, monitor, and optimize ."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-11.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 7: Extend, monitor, and optimize .

## Step 7: Extend, monitor, and optimize for production use cases

The tshello demonstration illustrates core capabilities that extend directly to production use cases. Your GitHub Actions workflows can now access any private resource in your tailnet using the same pattern.

For database migrations, your workflow can connect directly to PostgreSQL, MySQL, or MongoDB instances running in your tailnet. Replace the tshello test with actual migration commands:

```yaml
- name: Run database migrations
  run: |
    export DATABASE_URL="postgresql://user:pass@prod-db.tail-scale.ts.net:5432/my-app"
    npm run migrate:latest
    npm run migrate:status
```

The database remains completely private with no internet-facing ports. The connection is encrypted and authenticated through Tailscale and your audit logs show exactly which workflow accessed the database and when.

For API testing, your integration tests can hit internal services that aren't exposed to the internet:

```yaml
- name: Run API integration tests
  run: |
    export API_BASE_URL="https://staging-api.tail-scale.ts.net"
    npm test:integration
```

Your staging environment stays private while still being accessible for automated testing. The tests run with the same network access they'd have in production.

For Kubernetes deployments, you can use kubectl commands:

```yaml
- name: Deploy to Kubernetes
  run: |
    kubectl config set-cluster production --server=https://k8s-api.tail-scale.ts.net:6443
    kubectl apply -f ./k8s/production/
    kubectl rollout status deployment/my-app -n production
```

Your Kubernetes API server needs no public endpoint. The connection goes through your secure tailnet with full audit logging.

For pulling from private registries, Docker commands work without exposing your registry:

```yaml
- name: Build and push container
  run: |
    docker build -t registry.tail-scale.ts.net/my-app:${{ github.sha }} .
    docker push registry.tail-scale.ts.net/my-app:${{ github.sha }}
```

## Step 7: Extend, monitor, and optimize for production use cases (cont. 1)

Each of these scenarios follows the same pattern. Your workflow joins the tailnet, performs its operations with full access to private resources, then automatically disconnects. No manual cleanup, no lingering access, no exposed services.

Monitoring ephemeral nodes and optimizing workflow performance ensures your CI/CD pipelines run efficiently and securely. The Tailscale admin console provides visibility into all ephemeral connections, while strategic optimization reduces workflow execution time.

Monitor ephemeral nodes through the [Machines](https://console.tailscale.com/admin/machines) page during workflow execution. Each runner appears with its ephemeral status indicator and tag:ci label. The connection duration shows how long the workflow has been running. After job completion, these ephemeral nodes disappear automatically, keeping your machine list clean.

Review the authentication patterns in the [Logs](https://console.tailscale.com/admin/logs) page. Each workflow run generates log entries for auth key creation, node registration, and disconnection. Filter logs by the tag tag:ci to review all CI/CD activity. These logs help you understand usage patterns and troubleshoot connection issues.

Optimize workflow performance by [caching the Tailscale binary][docs-tailscale-github-action-cache-tailscale]. The GitHub Action handles this automatically, but you can tune the behavior:

```yaml
- name: Connect to Tailscale
  uses: tailscale/github-action@v4
  with:
    oauth-client-id: ${{ secrets.TS_OAUTH_CLIENT_ID }}
    oauth-secret: ${{ secrets.TS_OAUTH_SECRET }}
    tags: tag:ci
    version: '1.76.1'  # Pin version for consistency
    use-cache: 'true' # Enable caching
```

Pinning the Tailscale version ensures consistent behavior across workflow runs and maximizes cache hits, reducing download time.

For workflows that run multiple jobs needing Tailscale access, consider using [matrix strategies][xt-gh-actions]:
