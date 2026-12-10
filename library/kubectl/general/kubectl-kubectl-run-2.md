---
title: "kubectl run: Options (cont. 1)"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_run
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl run: Options (cont. 1)."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-run.md
  - by-subject/kubectl/general/kubectl-kubectl-run-3.md
---

# kubectl run

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_run · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl run: Options (cont. 1).

## Options (cont. 1)

| Flag | Description |
| --- | --- |
| -h, --help | help for run |
| --image string | The image for the container to run. |
| --image-pull-policy string | The image pull policy for the container. If left empty, this value will not be specified by the client and defaulted by the server. |
| -k, --kustomize string | Process a kustomization directory. This flag can't be used together with -f or -R. |
| -l, --labels string | Comma separated labels to apply to the pod. Will override previous values. |
| --leave-stdin-open | If the pod is started in interactive mode or with stdin, leave stdin open after the first attach completes. By default, stdin will be closed after the first attach completes. |
| -o, --output string | Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, templatefile, jsonpath, jsonpath-as-json, jsonpath-file). |
| --override-type string Default: "merge" | The method used to override the generated object: json, merge, or strategic. |
| --overrides string | An inline JSON override for the generated object. If this is non-empty, it is used to override the generated object. Requires that the object supply a valid apiVersion field. |
| --pod-running-timeout duration Default: 1m0s | The length of time (like 5s, 2m, or 3h, higher than zero) to wait until at least one pod is running |
| --port string | The port that this container exposes. |
| --privileged | If true, run the container in privileged mode. |
| -q, --quiet | If true, suppress prompt messages. |
| -R, --recursive | Process the directory used in -f, --filename recursively. Useful when you want to manage related manifests organized within the same directory. |
| --restart string Default: "Always" | The restart policy for this Pod. Legal values [Always, OnFailure, Never]. |
| --rm | If true, delete the pod after it exits. Only valid when attaching to the container, e.g. with '--attach' or with '-i/--stdin'. |

## Options (cont. 2)

| Flag | Description |
| --- | --- |
| --save-config | If true, the configuration of current object will be saved in its annotation. Otherwise, the annotation will be unchanged. This flag is useful when you want to perform kubectl apply on this object in the future. |
| --show-managed-fields | If true, keep the managedFields when printing objects in JSON or YAML format. |
| -i, --stdin | Keep stdin open on the container in the pod, even if nothing is attached. |
| --template string | Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang templates [http://golang.org/pkg/text/template/#pkg-overview]. |
| --timeout duration | The length of time to wait before giving up on a delete, zero means determine a timeout from the size of the object |
| -t, --tty | Allocate a TTY for the container in the pod. |
| --wait | If true, wait for resources to be gone before returning. This waits for finalizers. |
