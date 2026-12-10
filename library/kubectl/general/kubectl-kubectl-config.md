---
title: "kubectl config"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl config."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-config-2.md
---

# kubectl config

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl config.

Modify kubeconfig files

## Synopsis

Modify kubeconfig files using subcommands like "kubectl config set current-context my-context".

The loading order follows these rules:

1. If the --kubeconfig flag is set, then only that file is loaded. The flag may only be set once and no merging takes place.
2. If $KUBECONFIG environment variable is set, then it is used as a list of paths (normal path delimiting rules for your system). These paths are merged. When a value is modified, it is modified in the file that defines the stanza. When a value is created, it is created in the first file that exists. If no files in the chain exist, then it creates the last file in the list.
3. Otherwise, ${HOME}/.kube/config is used and no merging takes place.

```
kubectl config SUBCOMMAND
```

## Options

| Flag | Description |
| --- | --- |
| -h, --help | help for config |
| --kubeconfig string | use a particular kubeconfig file |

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
| --kuberc string | Path to the kuberc file to use for preferences. This can be disabled by exporting KUBECTL\_KUBERC=false feature gate or turning off the feature KUBERC=off. |
| --match-server-version | Require server version to match client version |
| -n, --namespace string | If present, the namespace scope for this CLI request |
| --password string | Password for basic authentication to the API server |
| --profile string Default: "none" | Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex|trace) |
| --profile-output string Default: "profile.pprof" | Name of the file to write the profile to |
