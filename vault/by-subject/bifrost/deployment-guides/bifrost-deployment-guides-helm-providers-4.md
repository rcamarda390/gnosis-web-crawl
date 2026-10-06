---
title: "Provider Setup: Provider Setup (continued 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Provider Setup (continued 6)."
relates_to: ["bifrost-deployment-guides-helm-providers", "bifrost-deployment-guides-helm-providers-3", "bifrost-deployment-guides-helm-providers-5"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Provider Setup (continued 6).

## Provider Setup (continued 6)

        ```yaml theme={null}
        # bedrock-static-values.yaml
        image:
          tag: "v1.4.11"

        bifrost:
          providers:
            bedrock:
              keys:
                - name: "bedrock-static"
                  value: ""
                  weight: 1
                  models: ["*"]
                  bedrock_key_config:
                    region: "us-east-1"
                    access_key: "env.AWS_ACCESS_KEY_ID"
                    secret_key: "env.AWS_SECRET_ACCESS_KEY"
                    deployments:
                      # Logical name -> Bedrock inference profile
                      anthropic.claude-3-5-sonnet: "us.anthropic.claude-3-5-sonnet-20240620-v1:0"

          providerSecrets:
            aws-access-key:
              existingSecret: "aws-credentials"
              key: "access-key-id"
              envVar: "AWS_ACCESS_KEY_ID"
            aws-secret-key:
              existingSecret: "aws-credentials"
              key: "secret-access-key"
              envVar: "AWS_SECRET_ACCESS_KEY"
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f bedrock-static-values.yaml
        ```
      </Tab>

      <Tab title="IRSA / EKS Pod Identity">
        When only `region` is set, Bifrost inherits credentials from the AWS SDK default chain - IRSA (IAM Roles for Service Accounts), EC2 instance profile, or `AWS_*` env vars.

        **Step 1 - Annotate the service account with the IAM role**

        ```bash theme={null}
        kubectl annotate serviceaccount bifrost \
          eks.amazonaws.com/role-arn="arn:aws:iam::123456789012:role/BifrostBedrockRole"
        ```

        ```yaml theme={null}
        serviceAccount:
          annotations:
            eks.amazonaws.com/role-arn: "arn:aws:iam::123456789012:role/BifrostBedrockRole"
        ```

        **Step 2 - Values file**

## Provider Setup (continued 7)

        ```yaml theme={null}
        # bedrock-irsa-values.yaml
        image:
          tag: "v1.4.11"

        serviceAccount:
          annotations:
            eks.amazonaws.com/role-arn: "arn:aws:iam::123456789012:role/BifrostBedrockRole"

        bifrost:
          providers:
            bedrock:
              keys:
                - name: "bedrock-irsa"
                  value: ""
                  weight: 1
                  models: ["*"]
                  bedrock_key_config:
                    region: "us-east-1"
                    # No access_key / secret_key - SDK uses IRSA token automatically
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f bedrock-irsa-values.yaml
        ```
      </Tab>

      <Tab title="STS AssumeRole">
        Assumes a cross-account role on top of the default credential chain.

        ```yaml theme={null}
        # bedrock-assumerole-values.yaml
        image:
          tag: "v1.4.11"

        bifrost:
          providers:
            bedrock:
              keys:
                - name: "bedrock-assumerole"
                  value: ""
                  weight: 1
                  models: ["*"]
                  bedrock_key_config:
                    region: "us-west-2"
                    # Source identity from pod's default chain, then assume this role
                    role_arn: "env.AWS_ROLE_ARN"
                    external_id: "env.AWS_EXTERNAL_ID"
                    session_name: "bifrost-session"
        ```

        ```bash theme={null}
        kubectl create secret generic aws-role-config \
          --from-literal=role-arn='arn:aws:iam::999999999999:role/CrossAccountBedrockRole' \
          --from-literal=external-id='your-external-id'
        ```
