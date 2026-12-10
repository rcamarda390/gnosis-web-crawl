---
title: "kubectl create priorityclass"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_priorityclass
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl create priorityclass."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-create-kubectl-create-priorityclass-2.md
---

# kubectl create priorityclass

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_priorityclass · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl create priorityclass.

Create a priority class with the specified name

## Synopsis

Create a priority class with the specified name, value, globalDefault and description.

```
kubectl create priorityclass NAME --value=VALUE --global-default=BOOL [--dry-run=server|client|none]
```

## Examples

```
  # Create a priority class named high-priority
  kubectl create priorityclass high-priority --value=1000 --description="high priority"

  # Create a priority class named default-priority that is considered as the global default priority
  kubectl create priorityclass default-priority --value=1000 --global-default=true --description="default priority"

  # Create a priority class named high-priority that cannot preempt pods with lower priority
  kubectl create priorityclass high-priority --value=1000 --description="high priority" --preemption-policy="Never"
```

## Options

| Flag | Description |
| --- | --- |
| --allow-missing-template-keys Default: true | If true, ignore any errors in templates when a field or map key is missing in the template. Only applies to golang and jsonpath output formats. |
| --description string | description is an arbitrary string that usually provides guidelines on when this priority class should be used. |
| --dry-run string[="unchanged"] Default: "none" | Must be "none", "server", or "client". If client strategy, only print the object that would be sent, without sending it. If server strategy, submit server-side request without persisting the resource. |
| --field-manager string Default: "kubectl-create" | Name of the manager used to track field ownership. |
| --global-default | global-default specifies whether this PriorityClass should be considered as the default priority. |
| -h, --help | help for priorityclass |
| -o, --output string | Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, templatefile, jsonpath, jsonpath-as-json, jsonpath-file). |
| --preemption-policy string Default: "PreemptLowerPriority" | preemption-policy is the policy for preempting pods with lower priority. |
| --save-config | If true, the configuration of current object will be saved in its annotation. Otherwise, the annotation will be unchanged. This flag is useful when you want to perform kubectl apply on this object in the future. |
| --show-managed-fields | If true, keep the managedFields when printing objects in JSON or YAML format. |
| --template string | Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang templates [http://golang.org/pkg/text/template/#pkg-overview]. |

## Options (cont. 1)

| Flag | Description |
| --- | --- |
| --validate string[="strict"] Default: "strict" | Must be one of: strict (or true), warn, ignore (or false). "true" or "strict" will use a schema to validate the input and fail the request if invalid. It will perform server side validation if ServerSideFieldValidation is enabled on the api-server, but will fall back to less reliable client-side validation if not. "warn" will warn about unknown or duplicate fields without blocking the request if server-side field validation is enabled on the API server, and behave as "ignore" otherwise. "false" or "ignore" will not perform any schema validation, silently dropping any unknown or duplicate fields. |
| --value int32 | the value of this priority class. |
