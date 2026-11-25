---
title: "Deploy a containerized app to Azure"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/app-service.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Deploy a containerized app to Azure."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service-2.md
---

# Deploy a containerized app to Azure

> Source: https://code.visualstudio.com/docs/containers/app-service.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy a containerized app to Azure.

In this guide you will learn how to:

- Create a container image for your application.
- Push the image to a container registry.
- Deploy the image to Azure App Service or Azure Container Apps.

## Prerequisites

- An Azure subscription.
- The [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers) and [Azure App Service](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azureappservice) extensions must be installed.
- A [web application](https://learn.microsoft.com/azure/app-service/tutorial-custom-container) that produces a container image. You could also follow [Create a sample ASP .NET Core application](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core.md) to create such application.
- You need a [Docker Hub](https://hub.docker.com/) account or an instance of [Azure Container Registry (ACR)](https://learn.microsoft.com/azure/container-registry/container-registry-get-started-portal).

## Create the application image

If you already have an image, skip this step and proceed to Push the image to a container registry step.

1. Open the application folder in VS Code.

2. Open Command Palette (kb(workbench.action.showCommands)) and use Container Images: Build Image... command to build the image.

Build container image

    You can find the image name in the output of the Build Image command, the same can be found in the Images pane of the Container Explorer.

Build image output

## Push the image to a container registry

Before deploying the image to an App Service or a Container App, the image must be uploaded to a container registry. The image can be uploaded to either [Azure Container Registry (ACR)](https://learn.microsoft.com/azure/container-registry/container-registry-get-started-portal) or [Docker Hub](https://hub.docker.com/).

1. Open the Container Explorer and select Connect Registry... icon under Registries group and follow the prompt. Choose the provider (Azure or Docker Hub) and provide the credential to connect to the registry.

Connect to Registry

2. Now the registry will be visible under Registries.

Registries

3. Optionally, tag the image. In order to upload an image to a registry, the image needs to be tagged with registry name so that the docker push command will upload it to the right registry.
    - To create a registry in Azure ACR, open the Registries section of the Container Explorer, sign in to Azure if not already signed in, and then right-click on the subscription you want to use, and choose Create Registry.
    - The image built in previous section will appear in the Container Explorer under Images section. Right-click and choose Tag....

Tag image
    - Specify the new name <your registry or username>/<image name>:<tag> and complete the
    tag action. For example, new image name for ACR named WebApp6 would be 'webapp6.azurecr.io/webapp6:latest' and for Docker Hub it would be 'myusername/webapp6:latest'.

4. The image will show up in the Container Explorer under the registry that the image tag points to. Select this image and choose Push. If the image has not yet been tagged, you will be prompted to choose a registry to push to, and the image will be tagged based on the selection.

Push image

5. Once the push command is completed. Refresh the registry node where the image is pushed to and the uploaded image will show up.

Refresh registry
