---
title: "kubectl proxy"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_proxy
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl proxy."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-proxy-2.md
---

# kubectl proxy

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_proxy · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl proxy.

Run a proxy to the Kubernetes API server

## Synopsis

Creates a proxy server or application-level gateway between localhost and the Kubernetes API server. It also allows serving static content over specified HTTP path. All incoming data enters through one port and gets forwarded to the remote Kubernetes API server port, except for the path matching the static content path.

```
kubectl proxy [--port=PORT] [--www=static-dir] [--www-prefix=prefix] [--api-prefix=prefix]
```

## Examples

```
  # To proxy all of the Kubernetes API and nothing else
  kubectl proxy --api-prefix=/

  # To proxy only part of the Kubernetes API and also some static files
  # You can get pods info with 'curl localhost:8001/api/v1/pods'
  kubectl proxy --www=/my/files --www-prefix=/static/ --api-prefix=/api/

  # To proxy the entire Kubernetes API at a different root
  # You can get pods info with 'curl localhost:8001/custom/api/v1/pods'
  kubectl proxy --api-prefix=/custom/

  # Run a proxy to the Kubernetes API server on port 8011, serving static content from ./local/www/
  kubectl proxy --port=8011 --www=./local/www/

  # Run a proxy to the Kubernetes API server on an arbitrary local port
  # The chosen port for the server will be output to stdout
  kubectl proxy --port=0

  # Run a proxy to the Kubernetes API server, changing the API prefix to k8s-api
  # This makes e.g. the pods API available at localhost:8001/k8s-api/v1/pods/
  kubectl proxy --api-prefix=/k8s-api
```

## Options

| Flag | Description |
| --- | --- |
| --accept-hosts string Default: "^localhost$,^127\.0\.0\.1$,^\[::1\]$" | Regular expression for hosts that the proxy should accept. |
| --accept-paths string Default: "^.\*" | Regular expression for paths that the proxy should accept. |
| --address string Default: "127.0.0.1" | The IP address on which to serve on. |
| --api-prefix string Default: "/" | Prefix to serve the proxied API under. |
| --append-server-path | If true, enables automatic path appending of the kube context server path to each request. |
| --disable-filter | If true, disable request filtering in the proxy. This is dangerous, and can leave you vulnerable to XSRF attacks, when used with an accessible port. |
| -h, --help | help for proxy |
| --keepalive duration | keepalive specifies the keep-alive period for an active network connection. Set to 0 to disable keepalive. |
| -p, --port int Default: 8001 | The port on which to run the proxy. Set to 0 to pick a random port. |
| --reject-methods string Default: "^$" | Regular expression for HTTP methods that the proxy should reject (example --reject-methods='POST,PUT,PATCH'). |
| --reject-paths string Default: "^/api/.\*/pods/.\*/exec, ^/api/.\*/pods/.\*/attach" | Regular expression for paths that the proxy should reject. Paths specified here will be rejected even accepted by --accept-paths. |
| -u, --unix-socket string | Unix socket on which to run the proxy. |
| -w, --www string | Also serve static files from the given directory under the specified prefix. |
| -P, --www-prefix string Default: "/static/" | Prefix to serve static files under, if static file directory is specified. |
