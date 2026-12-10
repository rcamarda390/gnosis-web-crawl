---
title: "kubectl apply: Options (cont. 1)"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_apply
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl apply: Options (cont. 1)."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-apply.md
  - by-subject/kubectl/general/kubectl-kubectl-apply-3.md
---

# kubectl apply

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_apply · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl apply: Options (cont. 1).

## Options (cont. 1)

| Flag | Description |
| --- | --- |
| -o, --output string | Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, templatefile, jsonpath, jsonpath-as-json, jsonpath-file). |
| --overwrite Default: true | Automatically resolve conflicts between the modified and live configuration by using values from the modified configuration |
| --prune | Automatically delete resource objects, that do not appear in the configs and are created by either apply or create --save-config. Should be used with either -l or --all. |
| --prune-allowlist strings | Overwrite the default allowlist with <group/version/kind> for --prune |
| -R, --recursive | Process the directory used in -f, --filename recursively. Useful when you want to manage related manifests organized within the same directory. |
| -l, --selector string | Selector (label query) to filter on, supports '=', '==', '!=', 'in', 'notin'.(e.g. -l key1=value1,key2=value2,key3 in (value3)). Matching objects must satisfy all of the specified label constraints. |
| --server-side | If true, apply runs in the server instead of the client. |
| --show-managed-fields | If true, keep the managedFields when printing objects in JSON or YAML format. |
| --subresource string | If specified, apply will operate on the subresource of the requested object. Only allowed when using --server-side. |
| --template string | Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang templates [http://golang.org/pkg/text/template/#pkg-overview]. |
| --timeout duration | The length of time to wait before giving up on a delete, zero means determine a timeout from the size of the object |

## Options (cont. 2)

| Flag | Description |
| --- | --- |
| --validate string[="strict"] Default: "strict" | Must be one of: strict (or true), warn, ignore (or false). "true" or "strict" will use a schema to validate the input and fail the request if invalid. It will perform server side validation if ServerSideFieldValidation is enabled on the api-server, but will fall back to less reliable client-side validation if not. "warn" will warn about unknown or duplicate fields without blocking the request if server-side field validation is enabled on the API server, and behave as "ignore" otherwise. "false" or "ignore" will not perform any schema validation, silently dropping any unknown or duplicate fields. |
| --wait | If true, wait for resources to be gone before returning. This waits for finalizers. |
