---
title: "Quick Start: Quick Start (continued 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Quick Start: Quick Start (continued 4)."
relates_to: ["bifrost-deployment-guides-helm", "bifrost-deployment-guides-helm-2", "bifrost-deployment-guides-helm-4"]
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Quick Start: Quick Start (continued 4).

## Quick Start (continued 4)

    <Tabs>
      <Tab title="Google Artifact Registry">
        ```bash theme={null}
        kubectl create secret docker-registry enterprise-registry-secret \
          --docker-server=us-west1-docker.pkg.dev \
          --docker-username=_json_key \
          --docker-password="$(cat service-account-key.json)" \
          --docker-email=your-email@example.com
        ```
      </Tab>

      <Tab title="AWS ECR">
        ```bash theme={null}
        kubectl create secret docker-registry enterprise-registry-secret \
          --docker-server=123456789.dkr.ecr.us-east-1.amazonaws.com \
          --docker-username=AWS \
          --docker-password=$(aws ecr get-login-password --region us-east-1)
        ```

        <Note>
          ECR tokens expire after 12 hours. Use the [ECR Credential Helper](https://github.com/awslabs/amazon-ecr-credential-helper) or [ECR Registry Creds operator](https://github.com/upmc-enterprises/registry-creds) for automatic refresh.
        </Note>
      </Tab>

      <Tab title="Azure ACR">
        ```bash theme={null}
        kubectl create secret docker-registry enterprise-registry-secret \
          --docker-server=yourregistry.azurecr.io \
          --docker-username=<service-principal-id> \
          --docker-password=<service-principal-password>
        ```
      </Tab>

      <Tab title="Self-Hosted Registry">
        ```bash theme={null}
        kubectl create secret docker-registry enterprise-registry-secret \
          --docker-server=registry.yourcompany.com \
          --docker-username=<username> \
          --docker-password=<password>
        ```
      </Tab>
    </Tabs>

    ## Step 3 - Create Required Secrets

## Quick Start (continued 5)

    ```bash theme={null}
    # Encryption key
    kubectl create secret generic bifrost-encryption \
      --from-literal=key="$(openssl rand -base64 32)"

    # Provider API keys
    kubectl create secret generic provider-keys \
      --from-literal=openai-api-key='sk-...' \
      --from-literal=anthropic-api-key='sk-ant-...'

    # Admin credentials (for dashboard + governance)
    kubectl create secret generic bifrost-admin-credentials \
      --from-literal=username='admin' \
      --from-literal=password='secure-admin-password'
    ```

    ## Step 4 - Install
