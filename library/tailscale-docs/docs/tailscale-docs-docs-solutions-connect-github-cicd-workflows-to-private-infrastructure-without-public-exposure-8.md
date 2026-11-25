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
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-9.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 6: Create the GitHub Actions work.

## Step 6: Create the GitHub Actions workflow

Next, you'll create a [GitHub Actions workflow][xt-gh-actions] that uses the [Tailscale GitHub Action][docs-tailscale-GitHub-action] to connect your runner to your tailnet, build the tshello app, and verify connectivity. This workflow demonstrates the complete pattern for accessing private resources from continuous integration continuous development (CI/CD) pipelines.

Create the GitHub Actions workflow directory structure in your repository:

```shell
mkdir -p .github/workflows
```

Create a YAML workflow file named .github/workflows/<name>.yml:

```shell
touch .github/workflows/<name>.yml
```

Start by defining the workflow name and triggers. This configuration runs the workflow on pushes to the main branch, pull requests, and manual triggers through the GitHub Actions interface.

```yaml
name: Test tshello with Tailscale

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
  workflow_dispatch:
```

Define the job and specify the runner. The workflow uses an Ubuntu runner provided by GitHub Actions.

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
```

The first step checks out your repository code, making it available to subsequent steps in the workflow.

```yaml
    - name: Checkout code
      uses: actions/checkout@v4
```

The next step sets up Go with the specified version. This ensures the runner has the correct Go toolchain for building and testing your application.

```yaml
    - name: Set up Go
      uses: actions/setup-go@v5
      with:
        go-version: '1.23'
```

The [Tailscale GitHub Action][docs-tailscale-GitHub-action] connects the runner to your tailnet. This step uses your OAuth credentials to authenticate and joins the runner as an [ephemeral node][docs-ephemeral-nodes] tagged with tag:ci. The runner receives a Tailscale IP address and can resolve other devices through [MagicDNS][docs-magicdns].

## Step 6: Create the GitHub Actions workflow (cont. 1)

```yaml
    - name: Connect to Tailscale
      uses: tailscale/github-action@v4
      with:
        oauth-client-id: ${{ secrets.TS_OAUTH_CLIENT_ID }}
        oauth-secret: ${{ secrets.TS_OAUTH_SECRET }}
        tags: tag:ci
        version: latest
```

After connecting to Tailscale, build the tshello application. The build process downloads dependencies and compiles the code.

```yaml
    - name: Build tshello
      run: |
        cd tshello
        go mod download
        go build -v ./...
```

Run the test suite with a timeout to prevent the tests from hanging if it encounters an issue. The tests verify that the application functions correctly and can communicate over the Tailscale network.

```yaml
    - name: Run tests
      run: |
        cd tshello
        go test -v -timeout 30s ./...
```

Verify the runner's Tailscale connection by checking its status and IP address. This step demonstrates that the runner successfully joined your tailnet and received a valid Tailscale IP address.

```yaml
    - name: Test connectivity
      run: |
        # Test that we can reach the Tailscale network
        tailscale status

        # Show our IP address
        tailscale ip -4
```

This workflow shows how the runner joins your tailnet as an ephemeral node with the tag:ci tag. The tshello app runs on the same runner, creating its own tsnet node that other devices in your tailnet can access.

Commit and push your workflow to GitHub:

```shell
git add .
git commit -m "Add GitHub workflow"
git push origin main
```

In a web browser, go to the Actions tab in your GitHub repository to ensure the workflow is running. Select it to [monitor][xt-gh-actions] the real-time logs as the runner connects to your tailnet, builds the tshello app, and runs the tests.

Your GitHub Actions workflow is now running with a secure connection to your tailnet. You can verify this connection and observe how ephemeral nodes behave in your infrastructure.
