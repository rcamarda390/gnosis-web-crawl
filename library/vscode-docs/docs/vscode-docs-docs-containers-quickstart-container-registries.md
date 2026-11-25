---
title: "Using container registries"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-container-registries.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Using container registries."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-container-registries-2.md
---

# Using container registries

> Source: https://code.visualstudio.com/docs/containers/quickstart-container-registries.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Using container registries.

A container registry is a storage and content delivery system, holding named container images, available in different tagged versions.

Users can connect to container registries from the following sources:

- [Azure Container Registry](https://learn.microsoft.com/azure/container-registry)
- [Docker Hub](https://hub.docker.com/)
- [GitHub](https://github.com) container registry
- Any generic private registry that supports the [Docker V2 api](https://docs.docker.com/registry/spec/api/)

## Push an image to a container registry

Before you can deploy a container image, the image must be uploaded to a container registry. The image can be uploaded to [Docker Hub](https://hub.docker.com/), [Azure Container Registry (ACR)](https://learn.microsoft.com/azure/container-registry/container-registry-get-started-portal) or another registry. You can follow the same steps to push the image regardless of whether you're pushing to Docker Hub, Azure Container Registries, or any other registry. If you don't already have an Azure Container Registry, you can create one during the Push step.

1. Open the Container Explorer, select Connect Registry... icon under the Registries view, and follow the prompt. Choose the provider (for example, Azure or Docker Hub) and provide the credential to connect to the registry. If prompted, install the [Azure Resources](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azureresourcegroups) extension.

Connect to Registry

2. Now the registry will be visible under Registries.

Registries

3. Optionally, tag the image. In order to upload an image to a registry, the image needs to be tagged with registry name so that the docker push will upload it to the right registry. If the image isn't tagged when you try to push it, VS Code asks you what registry you want to associate with the image.
    - Images you previously built appear in the Container Explorer under the Images view. Right-click and choose Tag....

Tag image
    - Specify the new name <your registry or username>/<image name>:<tag> and complete the
    tag action. For example, new image name for ACR would be mainacr.azurecr.io/webapp6:latest and for Docker Hub it would be myusername/webapp6:latest.

## Push an image to a container registry (cont. 1)

4. The image shows up in the Container Explorer in the Images view under the registry that the image tag points to. Select this image and choose Push. If the image has not yet been tagged, you're prompted to choose a registry to push to, or create a new registry, and the image is tagged based on the selection.

Push image

5. Once the push command is completed, refresh the registry node where the image is pushed to and the uploaded image will show up.

Refresh registry

## Docker Hub

This connects to [Docker Hub](https://hub.docker.com/) and lists all of the repositories and images under the given account.
Once you select this option, you will be required to type in your Docker Hub credentials.

Docker Hub

For each repository in the Docker Hub registry, here are the actions that can be performed:

- Pull repository: copies all of the images in a given repository locally
- Open in browser: opens the browser and navigates to the given repository on Docker Hub
- Refresh: refreshes the repository to reflect changes

For each tagged image in a repository, here are the actions that can be performed:

- Pull image: copies the latest version of the image locally
- Copy Full Tag: copies the full tag to the clipboard
- Deploy Image to Azure App Service: deploys the image to Azure App Service, see [Deploy images to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md) page
- Deploy Image to Azure Container Apps: deploys the image to Azure Container Apps, see [Deploy images to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md) page
- Open in browser: opens the browser and navigates to the given image on Docker Hub
