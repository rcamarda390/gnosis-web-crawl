---
title: "kubectl diff"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_diff
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl diff."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-diff-2.md
---

# kubectl diff

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_diff · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl diff.

Diff the live version against a would-be applied version

## Synopsis

Diff configurations specified by file name or stdin between the current online configuration, and the configuration as it would be if applied.

The output is always YAML.

KUBECTL\_EXTERNAL\_DIFF environment variable can be used to select your own diff command. Users can use external commands with params too, example: KUBECTL\_EXTERNAL\_DIFF="colordiff -N -u"

By default, the "diff" command available in your path will be run with the "-u" (unified diff) and "-N" (treat absent files as empty) options.

Exit status: 0 No differences were found. 1 Differences were found. >1 Kubectl or diff failed with an error.

Note: KUBECTL\_EXTERNAL\_DIFF, if used, is expected to follow that convention.

```
kubectl diff -f FILENAME
```

## Examples

```
  # Diff resources included in pod.json
  kubectl diff -f pod.json

  # Diff file read from stdin
  cat service.yaml | kubectl diff -f -
```

## Options

| Flag | Description |
| --- | --- |
| --concurrency int Default: 1 | Number of objects to process in parallel when diffing against the live version. Larger number = faster, but more memory, I/O and CPU over that shorter period of time. |
| --field-manager string Default: "kubectl-client-side-apply" | Name of the manager used to track field ownership. |
| -f, --filename strings | Filename, directory, or URL to files contains the configuration to diff |
| --force-conflicts | If true, server-side apply will force the changes against conflicts. |
| -h, --help | help for diff |
| -k, --kustomize string | Process the kustomization directory. This flag can't be used together with -f or -R. |
| --prune | Include resources that would be deleted by pruning. Can be used with -l and default shows all resources would be pruned |
| --prune-allowlist strings | Overwrite the default allowlist with <group/version/kind> for --prune |
| -R, --recursive | Process the directory used in -f, --filename recursively. Useful when you want to manage related manifests organized within the same directory. |
| -l, --selector string | Selector (label query) to filter on, supports '=', '==', '!=', 'in', 'notin'.(e.g. -l key1=value1,key2=value2,key3 in (value3)). Matching objects must satisfy all of the specified label constraints. |
| --server-side | If true, apply runs in the server instead of the client. |
| --show-managed-fields | If true, include managed fields in the diff. |
