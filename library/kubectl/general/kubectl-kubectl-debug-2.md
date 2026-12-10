---
title: "kubectl debug: Options"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_debug
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl debug: Options."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-debug.md
  - by-subject/kubectl/general/kubectl-kubectl-debug-3.md
---

# kubectl debug

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_debug · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl debug: Options.

## Options

| Flag | Description |
| --- | --- |
| --arguments-only | If specified, everything after -- will be passed to the new container as Args instead of Command. |
| --attach | If true, wait for the container to start running, and then attach as if 'kubectl attach ...' were called. Default false, unless '-i/--stdin' is set, in which case the default is true. |
| -c, --container string | Container name to use for debug container. |
| --copy-to string | Create a copy of the target Pod with this name. |
| --custom string | Path to a JSON or YAML file containing a partial container spec to customize built-in debug profiles. |
| --env stringToString Default: [] | Environment variables to set in the container. |
| -f, --filename strings | identifying the resource to debug |
| -h, --help | help for debug |
| --image string | Container image to use for debug container. |
| --image-pull-policy string | The image pull policy for the container. If left empty, this value will not be specified by the client and defaulted by the server. |
| --keep-annotations | If true, keep the original pod annotations.(This flag only works when used with '--copy-to') |
| --keep-init-containers Default: true | Run the init containers for the pod. Defaults to true.(This flag only works when used with '--copy-to') |
| --keep-labels | If true, keep the original pod labels.(This flag only works when used with '--copy-to') |
| --keep-liveness | If true, keep the original pod liveness probes.(This flag only works when used with '--copy-to') |
| --keep-readiness | If true, keep the original pod readiness probes.(This flag only works when used with '--copy-to') |
| --keep-startup | If true, keep the original startup probes.(This flag only works when used with '--copy-to') |
| --profile string Default: "legacy" | Options are "legacy", "general", "baseline", "netadmin", "restricted" or "sysadmin". |
| -q, --quiet | If true, suppress informational messages. |

## Options (cont. 1)

| Flag | Description |
| --- | --- |
| --replace | When used with '--copy-to', delete the original Pod. |
| --same-node | When used with '--copy-to', schedule the copy of target Pod on the same node. |
| --set-image stringToString Default: [] | When used with '--copy-to', a list of name=image pairs for changing container images, similar to how 'kubectl set image' works. |
| --share-processes Default: true | When used with '--copy-to', enable process namespace sharing in the copy. |
| -i, --stdin | Keep stdin open on the container(s) in the pod, even if nothing is attached. |
| --target string | When using an ephemeral container, target processes in this container name. |
| -t, --tty | Allocate a TTY for the debugging container. |
