---
title: "kubectl config set-credentials: Options"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config/kubectl_config_set-credentials
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl config set-credentials: Options."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-config-kubectl-config-set-credentials.md
  - by-subject/kubectl/general/kubectl-kubectl-config-kubectl-config-set-credentials-3.md
---

# kubectl config set-credentials

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_config/kubectl_config_set-credentials · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl config set-credentials: Options.

## Options

| Flag | Description |
| --- | --- |
| --auth-provider string | Auth provider for the user entry in kubeconfig |
| --auth-provider-arg strings | 'key=value' arguments for the auth provider |
| --client-certificate string | Path to client-certificate file for the user entry in kubeconfig |
| --client-key string | Path to client-key file for the user entry in kubeconfig |
| --embed-certs tristate[=true] | Embed client cert/key for the user entry in kubeconfig |
| --exec-api-version string | API version of the exec credential plugin for the user entry in kubeconfig |
| --exec-arg strings | New arguments for the exec credential plugin command for the user entry in kubeconfig |
| --exec-command string | Command for the exec credential plugin for the user entry in kubeconfig |
| --exec-env strings | 'key=value' environment values for the exec credential plugin |
| --exec-interactive-mode string | InteractiveMode of the exec credentials plugin for the user entry in kubeconfig |
| --exec-provide-cluster-info tristate[=true] | ProvideClusterInfo of the exec credentials plugin for the user entry in kubeconfig |
| -h, --help | help for set-credentials |
| --password string | password for the user entry in kubeconfig |
| --token string | token for the user entry in kubeconfig |
| --username string | username for the user entry in kubeconfig |

## Parent Options Inherited

| Flag | Description |
| --- | --- |
| --as string | Username to impersonate for the operation. User could be a regular user or a service account in a namespace. |
| --as-group strings | Group to impersonate for the operation, this flag can be repeated to specify multiple groups. |
| --as-uid string | UID to impersonate for the operation. |
| --as-user-extra strings | User extras to impersonate for the operation, this flag can be repeated to specify multiple values for the same key. |
| --cache-dir string Default: "$HOME/.kube/cache" | Default cache directory |
| --certificate-authority string | Path to a cert file for the certificate authority |
| --cluster string | The name of the kubeconfig cluster to use |
| --context string | The name of the kubeconfig context to use |
| --disable-compression | If true, opt-out of response compression for all requests to the server |
| --insecure-skip-tls-verify | If true, the server's certificate will not be checked for validity. This will make your HTTPS connections insecure |
| --kubeconfig string | use a particular kubeconfig file |
| --kuberc string | Path to the kuberc file to use for preferences. This can be disabled by exporting KUBECTL\_KUBERC=false feature gate or turning off the feature KUBERC=off. |
| --match-server-version | Require server version to match client version |
| -n, --namespace string | If present, the namespace scope for this CLI request |
| --profile string Default: "none" | Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex|trace) |
| --profile-output string Default: "profile.pprof" | Name of the file to write the profile to |
| --request-timeout string Default: "0" | The length of time to wait before giving up on a single server request. Non-zero values should contain a corresponding time unit (e.g. 1s, 2m, 3h). A value of zero means don't timeout requests. |
| -s, --server string | The address and port of the Kubernetes API server |
