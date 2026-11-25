---
title: "Python in a container: Deploy to Azure App Service or Azure Container Apps"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-python.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python in a container: Deploy to Azure App Service or Azure Container Apps."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python-3.md
---

# Python in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-python.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python in a container: Deploy to Azure App Service or Azure Container Apps.

## Deploy to Azure App Service or Azure Container Apps

Once the container image is built, it should appear in the Container Registry with the tag you specified. Now that it's built, you can deploy it to Azure App Service or Azure Container Apps. The [Azure App Service](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azureappservice) extension is recommended for deployments to Azure App Service, and the [Azure Container Apps](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azurecontainerapps) extension is required for deployments to Azure Container Apps. You can obtain both if you install the [Azure Tools extension pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack), which includes a package of tools for a wide range of Azure development scenarios.

1. Right-click on the image tag and choose Deploy Image to Azure App Service or Deploy Image to Azure Container Apps.

Deploy image to Azure App Service

1. Provide the name of the web site. This must be a unique name, and for Django apps, it must also be listed as a valid host name in the ALLOWED_HOSTS list in the settings.py file.

1. Provide a resource group, location, and App Service Plan. If you're just getting started, you can choose the free plan.

1. The image is deployed; the process might take a few minutes. Once it's deployed, a notification appears with a button you can use to access the site. You can also use the site's address, {appname}.azurewebsites.net where {appname} is the name you gave when creating it. If it doesn't work at first, try again in a few minutes. It's not uncommon for the first few attempts to time out or return an error. It just means the App Service isn't ready yet to receive requests.

1. Make a small change in the application code that's visible on one of the pages, and save the file.

1. Use the Azure icon to open the Resources view, and expand the node for your subscription to find the App Service that you deployed in the previous step.

## Deploy to Azure App Service or Azure Container Apps (cont. 1)

1. Right-click on the App Service node and look at the available options. Choose Deploy to Web App, and then specify your app folder to deploy it.

Deploy to Web App

   When warned that this will overwrite the previous deployment, choose Deploy to confirm.

   This might take a few minutes; you can monitor progress in the terminal window. When it finishes, a button with access to the site is given.

Browse website button

   Use the button and verify that your change is reflected on the site.

Congratulations, you've used Python in VS Code to create and deploy a web site that's hosted in the cloud and live on the internet!

## Free up resources

In the [Azure portal](https://portal.azure.com), delete the Resource Group to free up all resources that you created during this exercise.

## Next steps

You're done! Now that your container is ready, you may want to:

- [Learn about using Docker Compose](by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md)
- [Debug with Docker Compose](by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md)
- [Customize how you debug Python apps in a container](https://code.visualstudio.com/docs/containers/debug-python.md)
- [Customize your Docker build and run tasks](by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md)
- [Push your Django image to an Azure Container Registry](https://code.visualstudio.com/docs/containers/tutorial-django-push-to-registry.md)
- [Deploy to Azure Container Apps](https://learn.microsoft.com/azure/container-apps/deploy-visual-studio-code)
