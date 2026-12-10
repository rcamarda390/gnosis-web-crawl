---
title: "kubectl expose: Options"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_expose
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl expose: Options."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-expose.md
  - by-subject/kubectl/general/kubectl-kubectl-expose-3.md
---

# kubectl expose

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_expose · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl expose: Options.

## Options

| Flag | Description |
| --- | --- |
| --allow-missing-template-keys Default: true | If true, ignore any errors in templates when a field or map key is missing in the template. Only applies to golang and jsonpath output formats. |
| --cluster-ip string | ClusterIP to be assigned to the service. Leave empty to auto-allocate, or set to 'None' to create a headless service. |
| --dry-run string[="unchanged"] Default: "none" | Must be "none", "server", or "client". If client strategy, only print the object that would be sent, without sending it. If server strategy, submit server-side request without persisting the resource. |
| --external-ip string | Additional external IP address (not managed by Kubernetes) to accept for the service. If this IP is routed to a node, the service can be accessed by this IP in addition to its generated service IP. |
| --field-manager string Default: "kubectl-expose" | Name of the manager used to track field ownership. |
| -f, --filename strings | Filename, directory, or URL to files identifying the resource to expose a service |
| -h, --help | help for expose |
| -k, --kustomize string | Process the kustomization directory. This flag can't be used together with -f or -R. |
| -l, --labels string | Labels to apply to the service created by this call. |
| --load-balancer-ip string | IP to assign to the LoadBalancer. If empty, an ephemeral IP will be created and used (cloud-provider specific). |
| --name string | The name for the newly created object. |
| -o, --output string | Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, templatefile, jsonpath, jsonpath-as-json, jsonpath-file). |
| --override-type string Default: "merge" | The method used to override the generated object: json, merge, or strategic. |
| --overrides string | An inline JSON override for the generated object. If this is non-empty, it is used to override the generated object. Requires that the object supply a valid apiVersion field. |

## Options (cont. 1)

| Flag | Description |
| --- | --- |
| --port string | The port that the service should serve on. Copied from the resource being exposed, if unspecified |
| --protocol string | The network protocol for the service to be created. Default is 'TCP'. |
| -R, --recursive | Process the directory used in -f, --filename recursively. Useful when you want to manage related manifests organized within the same directory. |
| --save-config | If true, the configuration of current object will be saved in its annotation. Otherwise, the annotation will be unchanged. This flag is useful when you want to perform kubectl apply on this object in the future. |
| --selector string | A label selector to use for this service. Only equality-based selector requirements are supported. If empty (the default) infer the selector from the resource being exposed. |
| --session-affinity string | If non-empty, set the session affinity for the service to this; legal values: 'None', 'ClientIP' |
| --show-managed-fields | If true, keep the managedFields when printing objects in JSON or YAML format. |
| --target-port string | Name or number for the port on the container that the service should direct traffic to. Optional. |
| --template string | Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang templates [http://golang.org/pkg/text/template/#pkg-overview]. |
| --type string | Type for this service: ClusterIP, NodePort, LoadBalancer, or ExternalName. Default is 'ClusterIP'. |
