---
title: "Publishing Extensions: Publish an extension using Personal Access Tokens (Not Recommended)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Publishing Extensions: Publish an extension using Personal Access Tokens (Not Recommended)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-9.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-11.md
---

# Publishing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Publishing Extensions: Publish an extension using Personal Access Tokens (Not Recommended).

## Publish an extension using Personal Access Tokens (Not Recommended)

> [!IMPORTANT]
> Global PATs in Azure DevOps are retired on December 1, 2026. We recommend that you use secure automated publishing with Microsoft Entra ID instead of PATs. For more information, see [Retirement of global Personal Access Tokens in Azure DevOps](https://devblogs.microsoft.com/devops/retirement-of-global-personal-access-tokens-in-azure-devops/).

#### Get a Personal Access Token

You can create a Personal Access Token (PAT) through the Azure DevOps portal. For more information, see [Use Personal Access Tokens](https://learn.microsoft.com/azure/devops/organizations/accounts/use-personal-access-tokens-to-authenticate).

To create a PAT, follow these steps:

1. If you don't have an Azure DevOps organization yet, follow the steps in the [Create an organization](https://learn.microsoft.com/azure/devops/organizations/accounts/create-organization) article.

1. Go to the [Azure DevOps portal](https://go.microsoft.com/fwlink/?LinkId=307137), and select your organization.

1. Open the User settings dropdown menu next to your profile image and select Personal access tokens:

Personal settings menu

1. On the Personal Access Tokens page, select New Token:

Create new token button

1. In the Create a new personal access token modal, select the following details for the token:

    - Name: any name you want for the token
    - Organization: All accessible organizations
    - Expiration (optional): set the desired expiration date for the token
    - Scopes: Custom defined:
      - click Show all scopes link below the Scopes section
      - in the Scopes list, scroll to Marketplace and select Manage scope

Create personal access token

1. Click Create.

    You'll be presented with your newly created Personal Access Token. Copy it to the safe location, you'll need it to create a publisher.

## Next steps

- [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) - Learn more about VS Code's public Extension Marketplace.
- [Testing Extensions](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-testing-extension.md) - Add tests to your extension project to ensure high quality.
- [Bundling Extensions](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-bundling-extension.md) - Improve load times by bundling your extension files with webpack.

## I get a "You exceeded the number of allowed tags of 30" error when I try to publish my extension?

The Visual Studio Marketplace does not allow an extension package to have more than 30 keywords in the package.json. Limit the number of keywords/tags to maximum 30 to avoid this error.

## I get 403 Forbidden (or 401 Unauthorized) error when I try to publish my extension?

One easy mistake to make when creating the PAT (Personal Access Token) is to select a specific organization instead of All accessible organizations in the Organizations field dropdown. Another possible mistake is incorrect scope - you should set the Authorized Scopes to Marketplace (Manage) for the publish to work.

## I can't unpublish my extension through the vsce tool?

You may have changed your extension ID or publisher ID. You can also manage your extensions directly via the [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage). For example, update or unpublish.

## Why does vsce not preserve file attributes?

Note that when building and publishing your extension from Windows, all the files included in the extension package will lack POSIX file attributes, namely the executable bit. Some node_modules dependencies rely on those attributes to function properly. Publishing from Linux and macOS works as expected.

## Can I publish from a continuous integration (CI) build?

Yes, see the [Automated publishing](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md) section of the [Continuous Integration](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md) topic to learn how to configure Azure DevOps, GitHub Actions, and GitLab CI to automatically publish your extension to the Marketplace.
