---
title: "kubectl config: Parent Options Inherited (cont. 1)"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl config: Parent Options Inherited (cont. 1)."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-config.md
---

# kubectl config

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl config: Parent Options Inherited (cont. 1).

## Parent Options Inherited (cont. 1)

| Flag | Description |
| --- | --- |
| --request-timeout string Default: "0" | The length of time to wait before giving up on a single server request. Non-zero values should contain a corresponding time unit (e.g. 1s, 2m, 3h). A value of zero means don't timeout requests. |
| -s, --server string | The address and port of the Kubernetes API server |
| --storage-driver-buffer-duration duration Default: 1m0s | Writes in the storage driver will be buffered for this duration, and committed to the non memory backends as a single transaction |
| --storage-driver-db string Default: "cadvisor" | database name |
| --storage-driver-host string Default: "localhost:8086" | database host:port |
| --storage-driver-password string Default: "root" | database password |
| --storage-driver-secure | use secure connection with database |
| --storage-driver-table string Default: "stats" | table name |
| --storage-driver-user string Default: "root" | database username |
| --tls-server-name string | Server name to use for server certificate validation. If it is not provided, the hostname used to contact the server is used |
| --token string | Bearer token for authentication to the API server |
| --user string | The name of the kubeconfig user to use |
| --username string | Username for basic authentication to the API server |
| --version version[=true] | --version, --version=raw prints version information and quits; --version=vX.Y.Z... sets the reported version |
| --warnings-as-errors | Treat warnings received from the server as errors and exit with a non-zero exit code |

## See Also

* kubectl - kubectl controls the Kubernetes cluster manager
* kubectl config current-context - Display the current-context
* kubectl config delete-cluster - Delete the specified cluster from the kubeconfig
* kubectl config delete-context - Delete the specified context from the kubeconfig
* kubectl config delete-user - Delete the specified user from the kubeconfig
* kubectl config get-clusters - Display clusters defined in the kubeconfig
* kubectl config get-contexts - Describe one or many contexts
* kubectl config get-users - Display users defined in the kubeconfig
* kubectl config rename-context - Rename a context from the kubeconfig file
* kubectl config set - Set an individual value in a kubeconfig file
* kubectl config set-cluster - Set a cluster entry in kubeconfig
* kubectl config set-context - Set a context entry in kubeconfig
* kubectl config set-credentials - Set a user entry in kubeconfig
* kubectl config unset - Unset an individual value in a kubeconfig file
* kubectl config use-context - Set the current-context in a kubeconfig file
* kubectl config view - Display merged kubeconfig settings or a specified kubeconfig file
