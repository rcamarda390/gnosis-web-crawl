---
title: "On-Premise Deployment"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/on-premise.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use On-Premise Deployment."
relates_to: ["bifrost-deployment-guides-enterprise-on-premise-2"]
---

# On-Premise Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/on-premise.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use On-Premise Deployment.

> Deploy Bifrost Enterprise in on-premise or air-gapped environments using Docker credentials

Bifrost Enterprise supports on-premise deployments for environments that cannot use cloud-native identity federation. Images are pulled from GCP Artifact Registry using username/password authentication.

## Architecture

```mermaid theme={null}
flowchart LR
    subgraph OnPrem[On-Premise Environment]
        subgraph K8s[Kubernetes Cluster]
            Pod[Bifrost Pod]
            Secret[imagePullSecret]
        end
        Docker[Docker Daemon]
    end

    subgraph GCP[GCP]
        AR[Artifact Registry<br/>Bifrost Images]
    end

    Secret -->|Credentials| Pod
    Pod -->|Pull| AR
    Docker -->|Pull| AR
    AR -->|Image| Pod
    AR -->|Image| Docker
```

## Prerequisites

* Kubernetes cluster (v1.23+) or Docker runtime
* Network access to `us-central1-docker.pkg.dev` (or your designated region)
* Docker credentials provided by Bifrost team

<Note>
  Contact the Bifrost team to receive your Docker username and password credentials.
</Note>

## Credentials

The Bifrost team will provide you with:

| Credential | Description |
| - | - |
| **Username** | `_json_key` (fixed value for GCP Artifact Registry) |
| **Password** | Service account JSON key (base64 encoded or raw JSON) |
| **Registry** | `REGION-docker.pkg.dev` (e.g., `us-central1-docker.pkg.dev`) |
| **Repository** | `REGION-docker.pkg.dev/BIFROST_PROJECT/YOUR_HUB_SLUG` |

<Warning>
  Store credentials securely. Never commit them to version control or expose them in logs.
</Warning>

## Docker Deployment

### Step 1: Login to Registry

```bash theme={null}
# Using the JSON key file
cat bifrost-credentials.json | docker login -u _json_key --password-stdin https://REGION-docker.pkg.dev

# Or using the password directly
docker login -u _json_key -p "$(cat bifrost-credentials.json)" https://REGION-docker.pkg.dev
```

### Step 2: Pull the Image

```bash theme={null}
docker pull REGION-docker.pkg.dev/BIFROST_PROJECT/YOUR_HUB_SLUG/bifrost:latest
```

### Step 3: Run Bifrost

```bash theme={null}
docker run -d \
  --name bifrost \
  -p 8080:8080 \
  -v /path/to/config.json:/app/data/config.json:ro \
  -v /path/to/data:/app/data \
  REGION-docker.pkg.dev/BIFROST_PROJECT/YOUR_HUB_SLUG/bifrost:latest
```

## Step 1: Create Namespace

```bash theme={null}
kubectl create namespace bifrost
```

## Step 2: Create imagePullSecret

<Tabs>
  <Tab title="From JSON Key File">
    ```bash theme={null}
    kubectl create secret docker-registry bifrost-pull-secret \
      --docker-server=REGION-docker.pkg.dev \
      --docker-username=_json_key \
      --docker-password="$(cat bifrost-credentials.json)" \
      --namespace=bifrost
    ```
  </Tab>

  <Tab title="From Base64 Key">
    ```bash theme={null}
    # If you received a base64-encoded key
    kubectl create secret docker-registry bifrost-pull-secret \
      --docker-server=REGION-docker.pkg.dev \
      --docker-username=_json_key \
      --docker-password="$(echo 'BASE64_ENCODED_KEY' | base64 -d)" \
      --namespace=bifrost
    ```
  </Tab>

  <Tab title="Using YAML">
    ```yaml theme={null}
    apiVersion: v1
    kind: Secret
    metadata:
      name: bifrost-pull-secret
      namespace: bifrost
    type: kubernetes.io/dockerconfigjson
    data:
      .dockerconfigjson: <BASE64_ENCODED_DOCKER_CONFIG>
    ```

    Generate the base64-encoded config:

    ```bash theme={null}
    # Create docker config
    cat <<EOF > docker-config.json
    {
      "auths": {
        "REGION-docker.pkg.dev": {
          "username": "_json_key",
          "password": "$(cat bifrost-credentials.json | tr -d '\n')",
          "auth": "$(echo -n '_json_key:'$(cat bifrost-credentials.json | tr -d '\n') | base64 -w 0)"
        }
      }
    }
    EOF

    # Base64 encode for secret
    cat docker-config.json | base64 -w 0
    ```
  </Tab>
</Tabs>
