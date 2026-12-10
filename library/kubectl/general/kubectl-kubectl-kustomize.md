---
title: "kubectl kustomize"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl kustomize."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-kustomize-2.md
---

# kubectl kustomize

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl kustomize.

Build a kustomization target from a directory or URL

## Synopsis

Build a set of KRM resources using a 'kustomization.yaml' file. The DIR argument must be a path to a directory containing 'kustomization.yaml', or a git repository URL with a path suffix specifying same with respect to the repository root. If DIR is omitted, '.' is assumed.

```
kubectl kustomize DIR [flags]
```

## Examples

```
  # Build the current working directory
  kubectl kustomize

  # Build some shared configuration directory
  kubectl kustomize /home/config/production

  # Build from github
  kubectl kustomize https://github.com/kubernetes-sigs/kustomize.git/examples/helloWorld?ref=v1.0.6
```

## Options

| Flag | Description |
| --- | --- |
| --as-current-user | use the uid and gid of the command executor to run the function in the container |
| --enable-alpha-plugins | enable kustomize plugins |
| --enable-helm | Enable use of the Helm chart inflator generator. |
| -e, --env strings | a list of environment variables to be used by functions |
| --helm-api-versions strings | Kubernetes api versions used by Helm for Capabilities.APIVersions |
| --helm-command string Default: "helm" | helm command (path to executable) |
| --helm-debug | Enable debug output from the Helm chart inflator generator. |
| --helm-kube-version string | Kubernetes version used by Helm for Capabilities.KubeVersion |
| -h, --help | help for kustomize |
| --load-restrictor string Default: "LoadRestrictionsRootOnly" | if set to 'LoadRestrictionsNone', local kustomizations may load files from outside their root. This does, however, break the relocatability of the kustomization. |
| --mount strings | a list of storage options read from the filesystem |
| --network | enable network access for functions that declare it |
| --network-name string Default: "bridge" | the docker network to run the container in |
| -o, --output string | If specified, write output to this path. |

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
