---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 6: Create the GitHub Actions work"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 6: Create the GitHub Actions work."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-10.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 6: Create the GitHub Actions work.

## Step 6: Create the GitHub Actions workflow (cont. 2)

While your workflow runs, open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and check to ensure a device with a name like github-actions-runner tagged with tag:ci exists. This is your ephemeral GitHub runner. The device shows as connected for the duration of the workflow, then automatically disappears when the job completes.

You can also review the workflow logs in GitHub Actions. The "Verify Tailscale connection" step shows the runner's Tailscale IP address and status. This IP address is from the 100.64.0.0/10 [CGNAT][docs-100.x-addresses] range that Tailscale uses. Any device in your tailnet can reach this runner using this IP address during the workflow execution.

The "Test connectivity to tshello" step demonstrates that the tsnet-based app successfully joined your tailnet. The app receives its own [Tailscale identity][docs-tailscale-identity] and can authenticate connecting clients. In a production scenario, this same pattern lets your services identify which CI runner or user is making requests.

Check the [Logs](https://console.tailscale.com/admin/logs) page of the admin console. Here, you can access audit entries for the OAuth client creating an auth key and the ephemeral node joining and leaving your tailnet. These logs provide a complete audit trail of all CI/CD access to your infrastructure.

The ephemeral nature of these connections provides security benefit because ephemeral nodes exist only during job execution, reducing the attack surface. Each job gets fresh credentials that can't be reused. There's no accumulation of stale devices in your tailnet because unused ephemeral nodes are automatically cleaned up. The automatic cleanup eliminates manual maintenance.

You've successfully created a secure GitHub Actions workflow that connects to your private infrastructure without exposing services to the internet. Next, you'll explore how to extend this pattern to production scenarios.

## Step 6: Create the GitHub Actions workflow (cont. 3)

> Tip:
>
> You can access the complete code for the guide in the [tailscale-dev/secure-github-runners][xt-gh-secure-github-runners] repository on GitHub.
