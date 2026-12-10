---
title: "kubectl config set-credentials: Parent Options Inherited (cont. 1)"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config/kubectl_config_set-credentials
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl config set-credentials: Parent Options Inherited (cont. 1)."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-config-kubectl-config-set-credentials.md
  - by-subject/kubectl/general/kubectl-kubectl-config-kubectl-config-set-credentials-2.md
---

# kubectl config set-credentials

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config/kubectl_config_set-credentials · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl config set-credentials: Parent Options Inherited (cont. 1).

## Parent Options Inherited (cont. 1)

| Flag | Description |
| --- | --- |
| --storage-driver-buffer-duration duration Default: 1m0s | Writes in the storage driver will be buffered for this duration, and committed to the non memory backends as a single transaction |
| --storage-driver-db string Default: "cadvisor" | database name |
| --storage-driver-host string Default: "localhost:8086" | database host:port |
| --storage-driver-password string Default: "root" | database password |
| --storage-driver-secure | use secure connection with database |
| --storage-driver-table string Default: "stats" | table name |
| --storage-driver-user string Default: "root" | database username |
| --tls-server-name string | Server name to use for server certificate validation. If it is not provided, the hostname used to contact the server is used |
| --user string | The name of the kubeconfig user to use |
| --version version[=true] | --version, --version=raw prints version information and quits; --version=vX.Y.Z... sets the reported version |
| --warnings-as-errors | Treat warnings received from the server as errors and exit with a non-zero exit code |

## See Also

* kubectl config - Modify kubeconfig files
