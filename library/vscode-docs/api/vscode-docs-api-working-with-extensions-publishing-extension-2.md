---
title: "Publishing Extensions: Secure automated publishing to Visual Studio Marketplace"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Publishing Extensions: Secure automated publishing to Visual Studio Marketplace."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-3.md
---

# Publishing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Publishing Extensions: Secure automated publishing to Visual Studio Marketplace.

## Secure automated publishing to Visual Studio Marketplace

We recommend that extension publishing use federated identity to publish
extensions without storing long-lived secrets such as Personal Access Tokens
(PATs).

| CI/CD provider | Secure publishing method |
| -------------- | ------------------------ |
| GitHub Actions | Publish with GitHub Actions and Trusted Publishing (see below). |
| Azure Pipelines | Publish from Azure Pipelines with Microsoft Entra ID (see below). |
| Other CI/CD providers | Marketplace Trusted Publishing isn't supported. |

Marketplace Trusted Publishing doesn't currently support other OIDC providers.
Support for additional providers might be added in the future.

Both options remove stored publishing credentials and simplify credential
management. For more information, see
[Reduce PAT usage](https://devblogs.microsoft.com/devops/reducing-pat-usage-across-azure-devops/).

#### Publish with GitHub Actions and Trusted Publishing

Trusted Publishing uses OpenID Connect (OIDC) to publish from GitHub Actions
without storing a PAT as a repository secret.

First, create a Trusted Publishing policy for the workflow:

1. Sign in to the
   [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage).
1. Open the publisher that owns your extension.
1. Select Trusted Publishing.
1. Expand Create, and enter the policy details:
   - Policy name: A descriptive name, such as Release workflow.
   - Repository owner: The exact GitHub organization or user login that
     owns the repository, such as contoso.
   - Repository: The repository name without the owner, such as
     sample-extension.
   - Workflow: The workflow filename under .github/workflows, such as
     publish.yml.
   - Environment: If the workflow uses a GitHub environment, enter its
     exact name, such as production. Otherwise, leave this field empty.
1. Select Create.

## Secure automated publishing to Visual Studio Marketplace (cont. 1)

> [!NOTE]
> For a private repository, run the configured workflow within 48 hours after
> creating the policy. The first successful token exchange permanently
> activates the policy.

Next, grant the publishing job permission to request an OIDC token and publish
with vsce:

```yaml
jobs:
  publish:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
      - run: npm ci
      - run: npx @vscode/vsce publish --oidc
```

The Marketplace credential expires after 15 minutes. Each GitHub OIDC token can
be exchanged only once. For more information, see
[Visual Studio Marketplace Trusted Publishing](https://aka.ms/vsm/trustedpublishing) and
[Trusted Publishing in the vscode-vsce repository](https://github.com/microsoft/vscode-vsce#trusted-publishing).

#### Publish from Azure Pipelines with Microsoft Entra ID

1. Create a Service Connection (Azure DevOps)

   - Navigate to Project Settings → Service Connections
   - Create a new Azure Resource Manager connection
   - Select Workload Identity Federation (manual)
   - Save the connection in draft mode to collect required values later

2. Create a Managed Identity (Azure)

   - Create a user-assigned managed identity in Azure
   - Assign the Reader role
   - Record the following values: Client ID, Tenant ID, Subscription details

3. Configure Federated Credentials

   Establish link between Azure DevOps and Azure:

   - Add a federated credential to the managed identity
   - Exchange required values between systems:
      * From Azure DevOps → Azure: issuer and subject
      * From Azure → Azure DevOps: client ID, tenant ID, subscription
   - In Azure DevOps, select Verify and save

4. Grant Pipeline Access

   - Open the service connection
   - Grant access to the pipelines responsible for publishing

5. Retrieve Managed Identity Resource ID (one-time)
