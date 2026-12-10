---
title: "kubectl config get-contexts"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config/kubectl_config_get-contexts
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl config get-contexts."
relates_to:
---

# kubectl config get-contexts

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config/kubectl_config_get-contexts · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl config get-contexts.

Describe one or many contexts

## Synopsis

Display one or many contexts from the kubeconfig file.

```
kubectl config get-contexts [(-o|--output=)name)]
```

## Examples

```
  # List all the contexts in your kubeconfig file
  kubectl config get-contexts

  # Describe one context in your kubeconfig file
  kubectl config get-contexts my-context
```

## Options

| Flag | Description |
| --- | --- |
| -h, --help | help for get-contexts |
| --no-headers | When using the default or custom-column output format, don't print headers (default print headers). |
| -o, --output string | Output format. One of: (name). |

## Parent Options Inherited

| Flag | Description |
| --- | --- |
| --as string | Username to impersonate for the operation. User could be a regular user or a service account in a namespace. |
| --as-group strings | Group to impersonate for the operation, this flag can be repeated to specify multiple groups. |
| --as-uid string | UID to impersonate for the operation. |
| --as-user-extra strings | User extras to impersonate for the operation, this flag can be repeated to specify multiple values for the same key. |
| --cache-dir string Default: "$HOME/.kube/cache" | Default cache directory |
| --certificate-authority string | Path to a cert file for the certificate authority |
| --client-certificate string | Path to a client certificate file for TLS |
| --client-key string | Path to a client key file for TLS |
| --cluster string | The name of the kubeconfig cluster to use |
| --context string | The name of the kubeconfig context to use |
| --disable-compression | If true, opt-out of response compression for all requests to the server |
| --insecure-skip-tls-verify | If true, the server's certificate will not be checked for validity. This will make your HTTPS connections insecure |
| --kubeconfig string | use a particular kubeconfig file |
| --kuberc string | Path to the kuberc file to use for preferences. This can be disabled by exporting KUBECTL\_KUBERC=false feature gate or turning off the feature KUBERC=off. |
| --match-server-version | Require server version to match client version |
| -n, --namespace string | If present, the namespace scope for this CLI request |
| --password string | Password for basic authentication to the API server |
| --profile string Default: "none" | Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex|trace) |
| --profile-output string Default: "profile.pprof" | Name of the file to write the profile to |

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

* kubectl config - Modify kubeconfig files
