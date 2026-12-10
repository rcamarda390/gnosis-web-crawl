---
title: "kubectl drain"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_drain
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl drain."
relates_to:
  - by-subject/kubectl/general/kubectl-kubectl-drain-2.md
---

# kubectl drain

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated/kubectl_drain · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl drain.

Drain node in preparation for maintenance

## Synopsis

Drain node in preparation for maintenance.

The given node will be marked unschedulable to prevent new pods from arriving. 'drain' evicts the pods if the API server supports https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ eviction https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ . Otherwise, it will use normal DELETE to delete the pods. The 'drain' evicts or deletes all pods except mirror pods (which cannot be deleted through the API server). If there are daemon set-managed pods, drain will not proceed without --ignore-daemonsets, and regardless it will not delete any daemon set-managed pods, because those pods would be immediately replaced by the daemon set controller, which ignores unschedulable markings. If there are any pods that are neither mirror pods nor managed by a replication controller, replica set, daemon set, stateful set, or job, then drain will not delete any pods unless you use --force. --force will also allow deletion to proceed if the managing resource of one or more pods is missing.

'drain' waits for graceful termination. You should not operate on the machine until the command completes.

When you are ready to put the node back into service, use kubectl uncordon, which will make the node schedulable again.

https://kubernetes.io/images/docs/kubectl\_drain.svg Workflowhttps://kubernetes.io/images/docs/kubectl\_drain.svg

```
kubectl drain NODE
```

## Examples

```
  # Drain node "foo", even if there are pods not managed by a replication controller, replica set, job, daemon set, or stateful set on it
  kubectl drain foo --force

  # As above, but abort if there are pods not managed by a replication controller, replica set, job, daemon set, or stateful set, and use a grace period of 15 minutes
  kubectl drain foo --grace-period=900
```

## Options

| Flag | Description |
| --- | --- |
| --chunk-size int Default: 500 | Return large lists in chunks rather than all at once. Pass 0 to disable. |
| --delete-emptydir-data | Continue even if there are pods using emptyDir (local data that will be deleted when the node is drained). |
| --disable-eviction | Force drain to use delete, even if eviction is supported. This will bypass checking PodDisruptionBudgets, use with caution. |
| --dry-run string[="unchanged"] Default: "none" | Must be "none", "server", or "client". If client strategy, only print the object that would be sent, without sending it. If server strategy, submit server-side request without persisting the resource. |
| --force | Continue even if there are pods that do not declare a controller. |
| --grace-period int Default: -1 | Period of time in seconds given to each pod to terminate gracefully. If negative, the default value specified in the pod will be used. |
| -h, --help | help for drain |
| --ignore-daemonsets | Ignore DaemonSet-managed pods. |
| --pod-selector string | Label selector to filter pods on the node |
| -l, --selector string | Selector (label query) to filter on, supports '=', '==', '!=', 'in', 'notin'.(e.g. -l key1=value1,key2=value2,key3 in (value3)). Matching objects must satisfy all of the specified label constraints. |
| --skip-wait-for-delete-timeout int | If pod DeletionTimestamp older than N seconds, skip waiting for the pod. Seconds must be greater than 0 to skip. |
| --timeout duration | The length of time to wait before giving up, zero means infinite |
