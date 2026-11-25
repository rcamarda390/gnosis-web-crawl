---
title: "Using container registries: Azure Container Registry"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-container-registries.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Using container registries: Azure Container Registry."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-container-registries.md
---

# Using container registries

> Source: https://code.visualstudio.com/docs/containers/quickstart-container-registries.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Using container registries: Azure Container Registry.

## Azure Container Registry

This option requires the [Azure Resources](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azureresourcegroups) extension to be able to connect to your Azure account and display all of the different subscriptions and registries.
Once authenticated, the node Azure will display the subscriptions along with registries each have:

Azure Container Registry

For each registry, users have different actions that can be performed using the context menu:

Azure registry context menu

- Delete Registry: deletes the registry permanently
- Open in Portal: opens the browser and navigates to the registry in Azure Portal
- View Properties: opens the registry properties in a json format
- Refresh: refreshes the registry to reflect changes

For each repository in a given registry, here are the actions that can be performed:

Azure repository context menu

- Pull Repository: copies all of the images in a given repository locally
- Delete Repository: deletes the repository permanently
- Refresh: refreshes the repository to reflect changes

For each tagged image in a repository, here are the actions that can be performed:

Azure image context menu

## Azure Container Registry (cont. 1)

- Pull Image: copies the latest version of the image locally
- Copy Full Tag: copies the full tag to the clipboard
- Copy Image Digest: copies the image digest, which is a SHA256 hash identifier that Docker uses, to the clipboard. See [Docker Docs](https://docs.docker.com/engine/reference/commandline/images/#list-image-digests) for more info on image digests
- Inspect Image Manifest: inspects the image's registry manifest. This is not the same as inspecting the image when it is pulled locally.
- Deploy Image to Azure App Service: deploys the image to Azure App Service, see [Deploy images to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md) page
- Deploy Image to Azure Container Apps: deploys the image to Azure Container Apps, see [Deploy images to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md) page
- Untag Image: untags the image
- Delete Image: deletes the image permanently

## GitHub

This connects to container registries in your [GitHub](https://github.com/) account. Once you select this option, you are asked to type in your GitHub account credentials.

GitHub

For each repository in the GitHub registry, here are the actions that can be performed:

- Pull Repository: copies all of the images in a given repository locally
- Refresh: refreshes the repository to reflect changes

For each tagged image in a repository, here are the actions that can be performed:

- Pull Image: copies the latest version of the image locally
- Copy Full Tag: copies the full tag to the clipboard
- Copy Image Digest: copies the image digest, which is a SHA256 hash identifier that Docker uses, to the clipboard. See [Docker Docs](https://docs.docker.com/engine/reference/commandline/images/#list-image-digests) for more info on image digests
- Inspect Image Manifest: inspects the image's registry manifest. This is not the same as inspecting the image when it is pulled locally.
- Deploy Image to Azure App Service: deploys the image to Azure App Service, see [Deploy images to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md) page
- Deploy Image to Azure Container Apps: deploys the image to Azure Container Apps, see [Deploy images to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md) page

## Next steps

- [Deploy to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md)
