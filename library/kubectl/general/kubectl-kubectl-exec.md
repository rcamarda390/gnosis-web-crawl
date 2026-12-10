---
title: "kubectl exec"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_exec
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl exec."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-exec-2.md
---

# kubectl exec

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_exec · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl exec.

Execute a command in a container

## Synopsis

Execute a command in a container.

```
kubectl exec (POD | TYPE/NAME) [-c CONTAINER] [flags] -- COMMAND [args...]
```

## Examples

```
  # Get output from running the 'date' command from pod mypod, using the first container by default
  kubectl exec mypod -- date

  # Get output from running the 'date' command in ruby-container from pod mypod
  kubectl exec mypod -c ruby-container -- date

  # Switch to raw terminal mode; sends stdin to 'bash' in ruby-container from pod mypod
  # and sends stdout/stderr from 'bash' back to the client
  kubectl exec mypod -c ruby-container -i -t -- bash -il

  # List contents of /usr from the first container of pod mypod and sort by modification time
  # If the command you want to execute in the pod has any flags in common (e.g. -i),
  # you must use two dashes (--) to separate your command's flags/arguments
  # Also note, do not surround your command and its flags/arguments with quotes
  # unless that is how you would execute it normally (i.e., do ls -t /usr, not "ls -t /usr")
  kubectl exec mypod -i -t -- ls -t /usr

  # Get output from running 'date' command from the first pod of the deployment mydeployment, using the first container by default
  kubectl exec deploy/mydeployment -- date

  # Get output from running 'date' command from the first pod of the service myservice, using the first container by default
  kubectl exec svc/myservice -- date
```

## Options

| Flag | Description |
| --- | --- |
| -c, --container string | Container name. If omitted, use the kubectl.kubernetes.io/default-container annotation for selecting the container to be attached or the first container in the pod will be chosen |
| -f, --filename strings | to use to exec into the resource |
| -h, --help | help for exec |
| --pod-running-timeout duration Default: 1m0s | The length of time (like 5s, 2m, or 3h, higher than zero) to wait until at least one pod is running |
| -q, --quiet | Only print output from the remote session |
| -i, --stdin | Pass stdin to the container |
| -t, --tty | Stdin is a TTY |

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
