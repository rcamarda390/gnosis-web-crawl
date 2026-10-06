---
title: "Provider Setup: Provider Setup (continued 8)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Provider Setup (continued 8)."
relates_to: ["bifrost-deployment-guides-helm-providers", "bifrost-deployment-guides-helm-providers-4", "bifrost-deployment-guides-helm-providers-6"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Provider Setup (continued 8).

## Provider Setup (continued 8)

        ```yaml theme={null}
          providerSecrets:
            aws-role-arn:
              existingSecret: "aws-role-config"
              key: "role-arn"
              envVar: "AWS_ROLE_ARN"
            aws-external-id:
              existingSecret: "aws-role-config"
              key: "external-id"
              envVar: "AWS_EXTERNAL_ID"
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f bedrock-assumerole-values.yaml
        ```
      </Tab>
    </Tabs>

    **Batch API - S3 configuration**

    ```yaml theme={null}
    bedrock_key_config:
      region: "us-east-1"
      access_key: "env.AWS_ACCESS_KEY_ID"
      secret_key: "env.AWS_SECRET_ACCESS_KEY"
      batch_s3_config:
        buckets:
          - bucket_name: "my-bedrock-batch-bucket"
            prefix: "batch/"
            is_default: true
    ```
  </Tab>

  <Tab title="Google Vertex AI">
    ### Google Vertex AI

    Vertex requires `vertex_key_config` with `project_id` and `region`. Two auth modes:

    <Tabs>
      <Tab title="Service Account Key">
        ```bash theme={null}
        # Base64-encode the service account JSON
        SA_JSON=$(cat service-account-key.json | base64 -w 0)

        kubectl create secret generic gcp-credentials \
          --from-literal=service-account-json="${SA_JSON}"
        ```

## Provider Setup (continued 9)

        ```yaml theme={null}
        # vertex-sa-values.yaml
        image:
          tag: "v1.4.11"

        bifrost:
          providers:
            vertex:
              keys:
                - name: "vertex-sa-key"
                  value: ""
                  weight: 1
                  models: ["*"]
                  vertex_key_config:
                    project_id: "env.VERTEX_PROJECT_ID"
                    region: "us-central1"
                    auth_credentials: "env.VERTEX_AUTH_CREDENTIALS"

          providerSecrets:
            vertex-project-id:
              existingSecret: "gcp-credentials"
              key: "project-id"
              envVar: "VERTEX_PROJECT_ID"
            vertex-sa:
              existingSecret: "gcp-credentials"
              key: "service-account-json"
              envVar: "VERTEX_AUTH_CREDENTIALS"
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f vertex-sa-values.yaml
        ```
      </Tab>

      <Tab title="GKE Workload Identity / ADC">
        When `auth_credentials` is omitted, Bifrost calls `google.FindDefaultCredentials` - which resolves to:

        * GKE Workload Identity (recommended)
        * GCE metadata server (on Compute Engine / Cloud Run)
        * `GOOGLE_APPLICATION_CREDENTIALS` path
        * `gcloud auth application-default login` (developer machines)

        **Step 1 - Annotate the service account** (GKE Workload Identity)

        ```bash theme={null}
        gcloud iam service-accounts add-iam-policy-binding \
          bifrost-sa@my-project.iam.gserviceaccount.com \
          --role roles/iam.workloadIdentityUser \
          --member "serviceAccount:my-project.svc.id.goog[default/bifrost]"
        ```

        ```yaml theme={null}
        serviceAccount:
          annotations:
            iam.gke.io/gcp-service-account: "bifrost-sa@my-project.iam.gserviceaccount.com"
        ```

        **Step 2 - Values file**
