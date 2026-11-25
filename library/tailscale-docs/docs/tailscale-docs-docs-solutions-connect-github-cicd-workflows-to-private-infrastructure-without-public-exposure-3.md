---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 2: Create an OAuth client for eph"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 2: Create an OAuth client for eph."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-4.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 2: Create an OAuth client for eph.

## Step 2: Create an OAuth client for ephemeral access

Before creating the GitHub Action workflow, you need to configure a [Tailscale OAuth client][docs-oauth-clients] that generates ephemeral auth keys on demand. These auth keys let the GitHub runners join your tailnet as [ephemeral nodes][docs-ephemeral-nodes] tagged with tag:ci. Each workflow run gets a unique auth key that expires shortly after job completion. This approach eliminates the need to manage long-lived credentials or manually clean up unused devices.

Create a Tailscale OAuth client:

1. Open the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.
2. Select Credential.
3. Select OAuth.
4. (Optional) Give the credential a Description to help identify the client's purpose when reviewing access logs or managing multiple OAuth clients.
5. Select Continue.
6. Select the following OAuth scopes:

   * Devices > Core > Write
   * Keys > Auth Keys > Write

   In the tags field, add the tag:ci tag you created earlier.

   These scopes the OAuth client create auth keys that can register new devices (your GitHub runners) to your tailnet. The write permission is essential for the runners to join the tailnet.
7. Select Generate credential.
8. The admin console displays your client ID and client secret.

   > Warning:
   >
   > Copy both values immediately, because you won't be able to access the secret again.

Store these credentials as [secrets in your GitHub repository][xt-gh-actions].

1. Open your repository in GitHub.
2. Select Settings > Secrets and variables > Actions.
3. Create a repository secret TS_OAUTH_CLIENT_ID and paste your OAuth client ID.
4. Create a repository secret TS_OAUTH_SECRET and paste your OAuth client secret.

Your OAuth client is now ready to authenticate GitHub Actions workflows. Each workflow run will use these credentials to generate a unique, single-use auth key.

Next, you'll create an auth key that the Go test will use to verify connectivity.

## Step 3: Create an auth key for the Go test

For the Tailscale connectivity test (that you'll create in a later step) to work, you must create a reusable [auth key][docs-auth-keys] and use it to define the TS_AUTHKEY environment variable locally and in the GitHub repository secrets. The connectivity test part of the Go test you will create in a later step will use this auth key.

1. Open the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console.
2. Select Generate auth key.
3. Give the auth key a description to help you remember what it's for.
4. Enable Reusable.
5. Keep the expiration at 90 days.
6. Enable Ephemeral.
7. Enable Tags, then add the tag:ci tag you created earlier.
8. Select Generate key.

Save the auth key to a safe location where you can retrieve it later. You won't be able to access it again, and you'll need it to run the Go test you'll create later.

Next, add the auth key as a [secret in your GitHub repository][xt-gh-actions]. Go to your repository on GitHub and go to Settings > Secrets and variables > Actions. Create a new repository secret and name the secret TS_AUTHKEY and paste your auth key.

You've created an auth key for the Go test. Next, you'll create a basic tsnet app that the test will verify.

You've created your auth keys. Now you'll build a demo app you'll use to test your workflow.
