---
title: "kubectl reference"
category: general
audience: agent
tags: ["kubectl"]
source_url: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated
last_reviewed: 2026-12-10
verified_against: "kubectl v1.35 command reference snapshot 2026-12-10"
task: "Use kubectl reference."
relates_to:
  - by-subject/kubectl/general/kubectl-index-2.md
---

# kubectl reference

> Source: https://v1-35.docs.kubernetes.io/docs/reference/kubectl/generated · Verified against: kubectl v1.35 command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use kubectl reference.

kubectl alpha Commands for features in alpha

* kubectl alpha kuberc — Manage kuberc configuration files
* kubectl alpha kuberc set — Set values in the kuberc configuration
* kubectl alpha kuberc view — Display the current kuberc configuration

kubectl annotate Update the annotations on a resource

kubectl api-resources Print the supported API resources on the server

kubectl api-versions Print the supported API versions on the server, in the form of "group/version"

kubectl apply Apply a configuration to a resource by file name or stdin

* kubectl apply edit-last-applied — Edit latest last-applied-configuration annotations of a resource/object
* kubectl apply set-last-applied — Set the last-applied-configuration annotation on a live object to match the contents of a file
* kubectl apply view-last-applied — View the latest last-applied-configuration annotations of a resource/object

kubectl attach Attach to a running container

kubectl auth Inspect authorization

* kubectl auth can-i — Check whether an action is allowed
* kubectl auth reconcile — Reconciles rules for RBAC role, role binding, cluster role, and cluster role binding objects
* kubectl auth whoami — Experimental: Check self subject attributes

kubectl autoscale Auto-scale a deployment, replica set, stateful set, or replication controller

kubectl certificate Modify certificate resources

* kubectl certificate approve — Approve a certificate signing request
* kubectl certificate deny — Deny a certificate signing request

kubectl cluster-info Display cluster information

* kubectl cluster-info dump — Dump relevant information for debugging and diagnosis

kubectl completion Output shell completion code for the specified shell (bash, zsh, fish, or powershell)

kubectl config Modify kubeconfig files

## kubectl reference (continued 1)

* kubectl config current-context — Display the current-context
* kubectl config delete-cluster — Delete the specified cluster from the kubeconfig
* kubectl config delete-context — Delete the specified context from the kubeconfig
* kubectl config delete-user — Delete the specified user from the kubeconfig
* kubectl config get-clusters — Display clusters defined in the kubeconfig
* kubectl config get-contexts — Describe one or many contexts
* kubectl config get-users — Display users defined in the kubeconfig
* kubectl config rename-context — Rename a context from the kubeconfig file
* kubectl config set — Set an individual value in a kubeconfig file
* kubectl config set-cluster — Set a cluster entry in kubeconfig
* kubectl config set-context — Set a context entry in kubeconfig
* kubectl config set-credentials — Set a user entry in kubeconfig
* kubectl config unset — Unset an individual value in a kubeconfig file
* kubectl config use-context — Set the current-context in a kubeconfig file
* kubectl config view — Display merged kubeconfig settings or a specified kubeconfig file

kubectl cordon Mark node as unschedulable

kubectl cp Copy files and directories to and from containers

kubectl create Create a resource from a file or from stdin
