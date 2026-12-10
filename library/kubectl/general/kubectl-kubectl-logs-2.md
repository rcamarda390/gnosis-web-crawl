---
title: "kubectl logs: Options"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_logs
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl logs: Options."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-logs.md
  - by-subject/kubectl/general/kubectl-kubectl-logs-3.md
---

# kubectl logs

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_logs · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl logs: Options.

## Options

| Flag | Description |
| --- | --- |
| --all-containers | Get all containers' logs in the pod(s). |
| --all-pods | Get logs from all pod(s). Sets prefix to true. |
| -c, --container string | Print the logs of this container |
| -f, --follow | Specify if the logs should be streamed. |
| -h, --help | help for logs |
| --ignore-errors | If watching / following pod logs, allow for any errors that occur to be non-fatal |
| --insecure-skip-tls-verify-backend | Skip verifying the identity of the kubelet that logs are requested from. In theory, an attacker could provide invalid log content back. You might want to use this if your kubelet serving certificates have expired. |
| --limit-bytes int | Maximum bytes of logs to return. Defaults to no limit. |
| --max-log-requests int Default: 5 | Specify maximum number of concurrent logs to follow when using by a selector. Defaults to 5. |
| --pod-running-timeout duration Default: 20s | The length of time (like 5s, 2m, or 3h, higher than zero) to wait until at least one pod is running |
| --prefix | Prefix each log line with the log source (pod name and container name) |
| -p, --previous | If true, print the logs for the previous instance of the container in a pod if it exists. |
| -l, --selector string | Selector (label query) to filter on, supports '=', '==', '!=', 'in', 'notin'.(e.g. -l key1=value1,key2=value2,key3 in (value3)). Matching objects must satisfy all of the specified label constraints. |
| --since duration | Only return logs newer than a relative duration like 5s, 2m, or 3h. Defaults to all logs. Only one of since-time / since may be used. |
| --since-time string | Only return logs after a specific date (RFC3339). Defaults to all logs. Only one of since-time / since may be used. |
| --tail int Default: -1 | Lines of recent log file to display. Defaults to -1 with no selector, showing all log lines otherwise 10, if a selector is provided. |
| --timestamps | Include timestamps on each line in the log output |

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
