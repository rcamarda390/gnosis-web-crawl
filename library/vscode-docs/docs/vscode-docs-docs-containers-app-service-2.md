---
title: "Deploy a containerized app to Azure: Deploy the image to Azure"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/app-service.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Deploy a containerized app to Azure: Deploy the image to Azure."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md
---

# Deploy a containerized app to Azure

> Source: https://code.visualstudio.com/docs/containers/app-service.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy a containerized app to Azure: Deploy the image to Azure.

## Deploy the image to Azure

In the previous section, the image is pushed to a remote container registry. Now deploy this image to Azure App Service or Azure Container Apps.

1. In Container Explorer, navigate to your image under Registries, right-click on the tag, and select Deploy Image To Azure App Service... or Deploy Image to Azure Container Apps....

Deploy to Azure App Service

2. When prompted, provide the values for the App Service or Container App.
    - New web app name: The name must be unique across Azure.
    - Resource group: Select an existing resource group or create a new one.
    - App Service plan: Select an existing App Service Plan or create a new one. (An App Service Plan defines the physical resources that host the website; you can use a basic or free plan tier for this tutorial).

3. When deployment is complete, Visual Studio Code shows a notification with the website URL.

Deployment complete notification

4. You can also see the results in the Output panel of Visual Studio Code, in the Container Tools section.

Deployment complete output

5. To browse the deployed website, you can use kbstyle(Ctrl+click) to open the URL in the Output panel. You might need to wait a little while for the app to be live in Azure. The new App Service or Container App also appears in the Azure view in Visual Studio Code, where you can right-click the website and select Browse Website.

Web Application

## Next steps

Read on to learn more about

- [Azure Extensions](https://code.visualstudio.com/docs/azure/overview.md) - The Visual Studio Marketplace has hundreds of extensions for Azure and the cloud.
- [Deploying to Azure](https://code.visualstudio.com/docs/azure/deployment.md) - Learn step-by-step how to deploy your application to Azure.
- [Working with MongoDB](https://code.visualstudio.com/docs/azure/mongodb.md) - Create, manage, and query MongoDB databases from within VS Code.
