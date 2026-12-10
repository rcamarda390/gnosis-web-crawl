---
title: "kubectl set serviceaccount"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_set/kubectl_set_serviceaccount
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl set serviceaccount."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-set-kubectl-set-serviceaccount-2.md
---

# kubectl set serviceaccount

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_set/kubectl_set_serviceaccount · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl set serviceaccount.

Update the service account of a resource

## Synopsis

Update the service account of pod template resources.

Possible resources (case insensitive) can be:

replicationcontroller (rc), deployment (deploy), daemonset (ds), job, replicaset (rs), statefulset

```
kubectl set serviceaccount (-f FILENAME | TYPE NAME) SERVICE_ACCOUNT
```

## Examples

```
  # Set deployment nginx-deployment's service account to serviceaccount1
  kubectl set serviceaccount deployment nginx-deployment serviceaccount1

  # Print the result (in YAML format) of updated nginx deployment with the service account from local file, without hitting the API server
  kubectl set sa -f nginx-deployment.yaml serviceaccount1 --local --dry-run=client -o yaml
```

## Options

| Flag | Description |
| --- | --- |
| --all | Select all resources, in the namespace of the specified resource types |
| --allow-missing-template-keys Default: true | If true, ignore any errors in templates when a field or map key is missing in the template. Only applies to golang and jsonpath output formats. |
| --dry-run string[="unchanged"] Default: "none" | Must be "none", "server", or "client". If client strategy, only print the object that would be sent, without sending it. If server strategy, submit server-side request without persisting the resource. |
| --field-manager string Default: "kubectl-set" | Name of the manager used to track field ownership. |
| -f, --filename strings | Filename, directory, or URL to files identifying the resource to get from a server. |
| -h, --help | help for serviceaccount |
| -k, --kustomize string | Process the kustomization directory. This flag can't be used together with -f or -R. |
| --local | If true, set serviceaccount will NOT contact api-server but run locally. |
| -o, --output string | Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, templatefile, jsonpath, jsonpath-as-json, jsonpath-file). |
| -R, --recursive | Process the directory used in -f, --filename recursively. Useful when you want to manage related manifests organized within the same directory. |
| --show-managed-fields | If true, keep the managedFields when printing objects in JSON or YAML format. |
| --template string | Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang templates [http://golang.org/pkg/text/template/#pkg-overview]. |
