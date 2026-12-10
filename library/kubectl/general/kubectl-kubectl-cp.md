---
title: "kubectl cp"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_cp
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl cp."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-cp-2.md
---

# kubectl cp

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_cp · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl cp.

Copy files and directories to and from containers

## Synopsis

Copy files and directories to and from containers.

```
kubectl cp <file-spec-src> <file-spec-dest>
```

## Examples

```
  # !!!Important Note!!!
  # Requires that the 'tar' binary is present in your container
  # image.  If 'tar' is not present, 'kubectl cp' will fail.
  #
  # For advanced use cases, such as symlinks, wildcard expansion or
  # file mode preservation, consider using 'kubectl exec'.

  # Copy /tmp/foo local file to /tmp/bar in a remote pod in namespace <some-namespace>
  tar cf - /tmp/foo | kubectl exec -i -n <some-namespace> <some-pod> -- tar xf - -C /tmp/bar

  # Copy /tmp/foo from a remote pod to /tmp/bar locally
  kubectl exec -n <some-namespace> <some-pod> -- tar cf - /tmp/foo | tar xf - -C /tmp/bar

  # Copy /tmp/foo_dir local directory to /tmp/bar_dir in a remote pod in the default namespace
  kubectl cp /tmp/foo_dir <some-pod>:/tmp/bar_dir

  # Copy /tmp/foo local file to /tmp/bar in a remote pod in a specific container
  kubectl cp /tmp/foo <some-pod>:/tmp/bar -c <specific-container>

  # Copy /tmp/foo local file to /tmp/bar in a remote pod in namespace <some-namespace>
  kubectl cp /tmp/foo <some-namespace>/<some-pod>:/tmp/bar

  # Copy /tmp/foo from a remote pod to /tmp/bar locally
  kubectl cp <some-namespace>/<some-pod>:/tmp/foo /tmp/bar
```

## Options

| Flag | Description |
| --- | --- |
| -c, --container string | Container name. If omitted, use the kubectl.kubernetes.io/default-container annotation for selecting the container to be attached or the first container in the pod will be chosen |
| -h, --help | help for cp |
| --no-preserve | The copied file/directory's ownership and permissions will not be preserved in the container |
| --retries int | Set number of retries to complete a copy operation from a container. Specify 0 to disable or any negative value for infinite retrying. The default is 0 (no retry). |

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
| --kubeconfig string | Path to the kubeconfig file to use for CLI requests. |
| --kuberc string | Path to the kuberc file to use for preferences. This can be disabled by exporting KUBECTL\_KUBERC=false feature gate or turning off the feature KUBERC=off. |
| --match-server-version | Require server version to match client version |
| -n, --namespace string | If present, the namespace scope for this CLI request |
| --password string | Password for basic authentication to the API server |
| --profile string Default: "none" | Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex|trace) |
| --profile-output string Default: "profile.pprof" | Name of the file to write the profile to |
