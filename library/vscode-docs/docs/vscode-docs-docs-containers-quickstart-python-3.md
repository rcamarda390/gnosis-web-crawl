---
title: "Python in a container: Gunicorn modifications for Django and Flask apps (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-python.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python in a container: Gunicorn modifications for Django and Flask apps (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python-4.md
---

# Python in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-python.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python in a container: Gunicorn modifications for Django and Flask apps (cont. 1).

## Gunicorn modifications for Django and Flask apps (cont. 1)

   During the Containers: Add Docker Files to Workspace... command, you configure the path to the Flask instance, however, the Container Tools extension assumes your Flask instance variable is named app. If this is not the case, you must change the variable name in the Dockerfile.

   If your main module was in the root folder as a file named main.py and had a Flask instance variable was named myapp, the final argument in the command above will be "main:myapp". Within subfolders, the argument would be "subfolder1_name.subfolder2_name.main:myapp".

## Build, run, and debug the container

The Containers: Add Docker Files to Workspace... command automatically creates a Docker launch configuration to build and run your container in debug mode. To debug your Python app container:

1. Navigate to the file that contains your app's startup code, and set a breakpoint.

1. Navigate to Run and Debug and select Containers: Python - General, Containers: Python - Django, or Containers: Python - Flask, as appropriate.

Selected container debug configuration

1. Start debugging using the kb(workbench.action.debug.start) key.
    - The container image builds.
    - The container runs.
    - The python debugger stops at the breakpoint.

1. Step over this line once.
1. When ready, press continue.

The Container Tools extension will launch your browser to a randomly mapped port:

Django website launches

>Tip: To modify your Docker build settings, such as changing the image tag, navigate to .vscode -> tasks.json under the dockerBuild attribute in the docker-build task. Use IntelliSense within the file (kb(editor.action.triggerSuggest)) to display all other valid directives.

## Use the Container Explorer

The Container Explorer provides an interactive experience to examine and manage container assets such as containers, images, and so on. To see an example:

1. Navigate to the Container Explorer.
1. In the Containers tab, right-click on your container and choose View Logs.

Viewing the logs of a container

1. The output will be displayed in the terminal.

## Build the image in Azure

You can use the command Azure Container Registry: Build Image in Azure to build an image that you can then deploy to Azure App Service or Azure Container Apps.

1. Install the [Azure Resources extension](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azureresourcegroups). Open the Command Palette (kb(workbench.action.showCommands)) and search for the command Azure: Sign In. If you don't have an Azure account, you can sign up for a [free trial](https://azure.microsoft.com/free/?utm_source=campaign&utm_campaign=vscode-azure-account&mktingSource=vscode-azure-account).

1. There are two ways to invoke the build in Azure command. You can right-click on the Dockerfile, and choose Build Image in Azure. You can also use the Command Palette (kb(workbench.action.showCommands)) and search for the command Azure Container Registry: Build Image in Azure.

Invoke the command Build Image in Azure

1. Choose the name and tag for the built image. You'll use this to identify it in the container registry.

Choose the name and tag for the built image.

1. Choose the Azure subscription you want to use.

1. Choose an existing Azure Container Registry, or create a new one. When you create a new one, you're asked to provide the name, resource group, location, and an option for pricing, such as Basic, Standard, or Premium. You can read about the costs of these options at [Pricing - Container Registry](https://azure.microsoft.com/pricing/details/container-registry/).

1. Specify the base OS, Linux or Windows. This choice must be consistent with the Dockerfile.

Choose the base OS for the built image

The process of building the image might take a few minutes. You can track progress in the terminal. If you encounter an error (Error: failed to download context.), try using the Refresh option on the container registry and then request another build. Before rebuilding, manually delete the old image.
