---
title: "kubectl set env: Options"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_set/kubectl_set_env
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl set env: Options."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-set-kubectl-set-env.md
  - by-subject/kubectl/general/kubectl-kubectl-set-kubectl-set-env-3.md
---

# kubectl set env

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_set/kubectl_set_env · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl set env: Options.

## Options

| Flag | Description |
| --- | --- |
| --all | If true, select all resources in the namespace of the specified resource types |
| --allow-missing-template-keys Default: true | If true, ignore any errors in templates when a field or map key is missing in the template. Only applies to golang and jsonpath output formats. |
| -c, --containers string Default: "\*" | The names of containers in the selected pod templates to change - may use wildcards |
| --dry-run string[="unchanged"] Default: "none" | Must be "none", "server", or "client". If client strategy, only print the object that would be sent, without sending it. If server strategy, submit server-side request without persisting the resource. |
| -e, --env strings | Specify a key-value pair for an environment variable to set into each container. |
| --field-manager string Default: "kubectl-set" | Name of the manager used to track field ownership. |
| -f, --filename strings | Filename, directory, or URL to files the resource to update the env |
| --from string | The name of a resource from which to inject environment variables |
| -h, --help | help for env |
| --keys strings | Comma-separated list of keys to import from specified resource |
| -k, --kustomize string | Process the kustomization directory. This flag can't be used together with -f or -R. |
| --list | If true, display the environment and any changes in the standard format. this flag will removed when we have kubectl view env. |
| --local | If true, set env will NOT contact api-server but run locally. |
| -o, --output string | Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, templatefile, jsonpath, jsonpath-as-json, jsonpath-file). |
| --overwrite Default: true | If true, allow environment to be overwritten, otherwise reject updates that overwrite existing environment. |
| --prefix string | Prefix to append to variable names |

## Options (cont. 1)

| Flag | Description |
| --- | --- |
| -R, --recursive | Process the directory used in -f, --filename recursively. Useful when you want to manage related manifests organized within the same directory. |
| --resolve | If true, show secret or configmap references when listing variables |
| -l, --selector string | Selector (label query) to filter on, supports '=', '==', '!=', 'in', 'notin'.(e.g. -l key1=value1,key2=value2,key3 in (value3)). Matching objects must satisfy all of the specified label constraints. |
| --show-managed-fields | If true, keep the managedFields when printing objects in JSON or YAML format. |
| --template string | Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang templates [http://golang.org/pkg/text/template/#pkg-overview]. |
