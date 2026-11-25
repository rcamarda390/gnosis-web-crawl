---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-2.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure.

Last validated Jan 23, 2026

Continuous integration and continuous development (CI/CD) pipelines, such as [GitHub Actions][xt-gh-actions] workflows, often need to access private infrastructure including databases, internal APIs, and Kubernetes clusters. Traditional approaches force you into security compromises around the choice to use public infrastructure (GitHub-hosted runners) or maintain your own infrastructure (self-hosted runners). Hosted runners offer flexibility and zero maintenance, but risk exposing internal services and creating vulnerabilities. [Self-hosted runners][xt-gh-self-hosted-runners] increase security but remove the benefits of GitHub's managed infrastructure and add operational overhead.

You can have the low-maintenance of GitHub-hosted runners and the security of self-hosted runners (with no need to [create complicated setups][xt-gh-secure-runners]) by using Tailscale to secure runner access to your private infrastructure. The Tailscale GitHub action creates ephemeral, authenticated connections that expire shortly after workflow execution. Your private resources remain unexposed while GitHub's hosted runners connect securely through your Tailscale network (known as a tailnet).

In this guide, you'll implement secure CI/CD patterns using Tailscale's [OAuth clients][docs-oauth-clients], the [Tailscale GitHub Action][docs-tailscale-github-action], and the [tsnet library][docs-tsnet]. You'll build a demonstration app called tshello that proves GitHub runners can access internal services and authenticate connecting users through Tailscale's [identity][docs-tailscale-identity] layer. The patterns you establish extend directly to production scenarios, including database migrations, API testing, and Kubernetes deployments, without exposing services or managing persistent credentials.

## Prerequisites

Before you begin this guide you'll need:

* A [Tailscale account][co-start] with [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) privileges.
* A local device with Go 1.23 or later installed for creating and testing the demonstration app. The instructions in this guide assume the device is Unix-based (such as macOS or Linux).
* A device running in your Tailscale network (known as a tailnet) to test connectivity with the [runner][xt-gh-runner].
* A GitHub repository for which you have [collaborator permissions][xt-gh-account-and-profile].
* Basic familiarity with [GitHub Actions workflow syntax][xt-gh-workflow-syntax], [Tailscale tags][docs-tags], [Go syntax][xt-go-syntax], and [Go tests][xt-go-tests].

## Step 1: Create identity and access controls for workflow runners

Start by creating an identity for the workflow runners. You'll use this identity to authenticate the [ephemeral nodes][docs-ephemeral-nodes] that the runners use and apply [access controls][docs-access-control] that restrict what resources the runners can access.

Do this by editing your [tailnet policy file][docs-tailnet-policy-file] to define ownership of the tag:ci tag through the tagOwners section and create access rules using the grants section.

The tag ownership section defines the tag and which users can apply it to devices while the grants determine what resources tagged devices can access.

Open the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console. If you haven't customized your policy file before, it exhibits the default configuration. You'll add new sections while preserving any existing rules. You can edit the tailnet policy file using the JSON editor or the visual editor.
