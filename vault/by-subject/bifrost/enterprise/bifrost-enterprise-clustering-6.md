---
title: "Clustering: Configuration"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Configuration."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-5", "bifrost-enterprise-clustering-7"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Configuration.

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "kubernetes",
      "service_name": "bifrost-cluster",
      "k8s_namespace": "default",
      "k8s_label_selector": "app=bifrost"
    },
    "gossip": {
      "port": 10101,
      "config": {
        "timeout_seconds": 10,
        "success_threshold": 3,
        "failure_threshold": 3
      }
    }
  }
}
```

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| `k8s_namespace` | No | Kubernetes namespace to search (if empty we pick the "default" as the namespace). If you are using a custom namespace, make sure to provide it here. | `"production"` |
| `k8s_label_selector` | Yes | Label selector for pod discovery | `"app=bifrost"`, `"app=bifrost,env=prod"` |

## Kubernetes Deployment Example

<Tabs>
  <Tab title="StatefulSet">
    ```yaml theme={null}
    apiVersion: apps/v1
    kind: StatefulSet
    metadata:
      name: bifrost
      namespace: default
    spec:
      serviceName: bifrost-cluster
      replicas: 3
      selector:
        matchLabels:
          app: bifrost
      template:
        metadata:
          labels:
            app: bifrost
        spec:
          serviceAccountName: bifrost
          containers:
          - name: bifrost
            image: <enterprise_repo_base_url>/bifrost:latest
            ports:
            - containerPort: 8080
              name: http
            - containerPort: 10101
              name: gossip
            - containerPort: 10102
              name: grpc
            volumeMounts:
            - name: config
              mountPath: /etc/bifrost
          volumes:
          - name: config
            configMap:
              name: bifrost-config
    ---
    apiVersion: v1
    kind: ServiceAccount
    metadata:
      name: bifrost
      namespace: default
    ---
    apiVersion: rbac.authorization.k8s.io/v1
    kind: Role
    metadata:
      name: bifrost-pod-reader
      namespace: default
    rules:
    - apiGroups: [""]
      resources: ["pods"]
      verbs: ["get", "list", "watch"]
    ---
    apiVersion: rbac.authorization.k8s.io/v1
    kind: RoleBinding
    metadata:
      name: bifrost-pod-reader
      namespace: default
    subjects:
    - kind: ServiceAccount
      name: bifrost
      namespace: default
    roleRef:
      kind: Role
      name: bifrost-pod-reader
      apiGroup: rbac.authorization.k8s.io
    ```
  </Tab>

## Kubernetes Deployment Example (cont. 1)

  <Tab title="Deployment">
    ```yaml theme={null}
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: bifrost
      namespace: default
    spec:
      replicas: 3
      selector:
        matchLabels:
          app: bifrost
      template:
        metadata:
          labels:
            app: bifrost
        spec:
          serviceAccountName: bifrost
          containers:
          - name: bifrost
            image: <enterprise_repo_base_url>/bifrost:latest
            ports:
            - containerPort: 8080
              name: http
            - containerPort: 10101
              name: gossip
            - containerPort: 10102
              name: grpc
            volumeMounts:
            - name: config
              mountPath: /etc/bifrost
          volumes:
          - name: config
            configMap:
              name: bifrost-config
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: bifrost-cluster
      namespace: default
    spec:
      clusterIP: None
      selector:
        app: bifrost
      ports:
      - port: 10101
        name: gossip
      - port: 10102
        name: grpc
    ```
  </Tab>
</Tabs>
