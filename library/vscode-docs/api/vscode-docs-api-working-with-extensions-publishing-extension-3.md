---
title: "Publishing Extensions: Secure automated publishing to Visual Studio Marketplace (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Publishing Extensions: Secure automated publishing to Visual Studio Marketplace (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-4.md
---

# Publishing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Publishing Extensions: Secure automated publishing to Visual Studio Marketplace (cont. 2).

## Secure automated publishing to Visual Studio Marketplace (cont. 2)

   - Run an Azure CLI task to retrieve the identity information:
      ```yaml
      steps:
      - task: AzureCLI@2
        displayName: 'Get identity details'
        inputs:
          azureSubscription: <ServiceConnectionName>
          scriptType: pscore
          scriptLocation: inlineScript
          inlineScript: |
            az rest -u https://app.vssps.visualstudio.com/_apis/profile/profiles/me --resource 499b84ac-1321-427f-aa17-267ca6975798
      ```
   - From the output JSON, capture the managed identity resource ID (the id field).

6. Authorize the Identity in Visual Studio Marketplace

   - Add the managed identity (using its resource ID) as a member of your publisher.
   - Assign the Contributor role

7. Configure the CI/CD Pipeline

   - Set up your Azure Pipelines CI/CD workflow
   - Replace PAT-based authentication with the identity-based approach

8. Publish Using Managed Identity

   - In your pipeline, generate a Microsoft Entra ID (AAD) access token via Azure CLI.
   - Use the token with your publishing commands (for example: vsce publish --azure-credential).

Sample YAML tasks.  Replace <ExtensionDirectory> with the extension directory path.

```yaml
# Install VS Code Extension Manager (vsce >= v2.26.1 needed) and dependencies
- script: |
    cd <ExtensionDirectory>
    npm install -g @vscode/vsce
    npm install
  displayName: "Install vsce and dependencies"

# Publish
- task: AzureCLI@2
  displayName: 'Publish using managed identity'
  inputs:
    azureSubscription: <ServiceConnectionName>
    scriptType: pscore
    scriptLocation: inlineScript
    inlineScript: |
      cd <ExtensionDirectory>
      vsce publish --azure-credential
```

## Create a publisher

A publisher is an identity that can publish extensions to the Visual Studio Code Marketplace. Every extension needs to include a publisher identifier in its [package.json file](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md).

To create a publisher:

1. Go to the [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage).
1. Log in with your Microsoft account. If you use a Personal Access Token, sign in with the same account that created it.
1. Click Create publisher in the pane on the left.
1. In the new page, specify the mandatory parameters for a new publisher - identifier and name (ID and Name fields respectively):

    - ID: the unique identifier for your publisher in Marketplace that will be used in your extension URLs. ID cannot be changed once created.
    - Name: the unique name of your publisher that will be displayed in Marketplace with your extensions. This can be your company or brand name.

    Below is an example of publisher identifier and name for the Python extension:

Example of publisher identifier and name

1. Optionally, fill out the rest of the fields.
1. Click Create
1. Verify the newly created publisher using vsce. In your terminal, run the following command, and when prompted, type the Personal Access Token created in the previous step:

    ```bash
    vsce login <publisher id>

    https://marketplace.visualstudio.com/manage/publishers/
    Personal Access Token for publisher '<publisher id>': ****************************************************

    The Personal Access Token verification succeeded for the publisher '<publisher id>'.
    ```

Once verified, you are ready to publish an extension.

## Publish an extension

You can publish an extension in two ways:

1. Automatically, using vsce publish command:

    ```bash
    vsce publish
    ```

    If you haven't already provided your personal access token with the vsce login command above, vsce will ask for it.

1. Manually, using vsce package to package the extension into the installable VSIX format and then uploading it to the [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage):

Add an extension through management page
