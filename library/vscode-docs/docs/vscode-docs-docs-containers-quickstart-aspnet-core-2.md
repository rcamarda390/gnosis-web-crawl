---
title: "ASP.NET Core in a container: Test the service container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-aspnet-core.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use ASP.NET Core in a container: Test the service container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core-3.md
---

# ASP.NET Core in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-aspnet-core.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ASP.NET Core in a container: Test the service container.

## Test the service container

1. Right-click on the image built in previous step and choose Run or Run Interactive. The container should start and you should be able to see it in the "Containers" view of the Container Explorer:

Running service container

1. Open the web browser and navigate to [http://localhost:5000/WeatherForecast](http://localhost:5000/WeatherForecast). You should see weather data in JSON format, similar to following:

   ```jsonc
   [
       {"date":"2019-11-07T23:31:57.0527092+00:00","temperatureC":4,"temperatureF":39,"summary":"Bracing"},
       {"date":"2019-11-08T23:31:57.0539243+00:00","temperatureC":-19,"temperatureF":-2,"summary":"Freezing"},
       {"date":"2019-11-09T23:31:57.0539269+00:00","temperatureC":2,"temperatureF":35,"summary":"Freezing"},
       {"date":"2019-11-10T23:31:57.0539275+00:00","temperatureC":-4,"temperatureF":25,"summary":"Freezing"},
       {"date":"2019-11-11T23:31:57.053928+00:00","temperatureC":9,"temperatureF":48,"summary":"Bracing"}
    ]
   ```

## Test the service container (cont. 1)

   > By default Docker will assign a randomly chosen host port to a port exposed by a container (the container port). In our application the exposed (container) port is 5000. When you issue Run command for an image, VS Code will try to use the same port number for the host port and container port. This makes it easy to remember which port to use to communicate with the container, but it won't work if the host port is already in use.
   >
   > If you cannot see the data from the container in your browser, make sure there are no errors reported by the docker run command (look at the command output in the terminal window). You can also verify which host port is using by the container by right-clicking the container in the Container Explorer and choosing Inspect. This will open a JSON document that describes the container in detail. Search for PortBindings element, for example:
   >
   > ```jsonc
   > "PortBindings": {
   >   "5000/tcp": [
   >     {
   >       "HostIp": "",
   >       "HostPort": "5000"
   >     }
   >   ]
   > },
   > ```

1. When done testing, right-click the container in the Container Explorer and choose Stop.

## Debug in container

When Docker files were added to the application, the Container Tools extension also added a VS Code debugger configuration for debugging the service when it is running inside a container. The extension will automatically detect the protocol and port that the service is using and point the browser to the service, but we need to tell it what URL path to use.

1. Set a breakpoint at the beginning of the code for the Get() method of the Controllers/WeatherForecastController.cs file.
1. Open .vscode/launch.json file and find Containers: .NET Core Launch debug configuration.
1. Add dockerServerReadyAction to Containers: .NET Core Launch configuration:

    ```json
    "dockerServerReadyAction": {
        "uriFormat": "%s://localhost:%s/WeatherForecast"
    }
    ```

1. Make sure the configuration is selected as active:

Selected Docker debug configuration

1. Start debugging (kb(workbench.action.debug.start)).
    - The debug version of the service container builds and starts.
    - The browser opens to request a new weather forecast.
    - The breakpoint in the WeatherForecastController is hit.

You can use specific port on the host by changing the Docker run options used by docker-run: debug task (defined in .vscode/tasks.json file). For example, if you want to use the same port (5000) to expose the service, the docker-run: debug task definition would look like this:

```json
{
    "type": "docker-run",
    "label": "docker-run: debug",
    "dependsOn": [
        "docker-build: debug"
    ],
    "dockerRun": {
        "ports": [
            { "hostPort": 5000, "containerPort": 5000 }
        ]
    },
    "netCore": {
        "appProject": "${workspaceFolder}/netcorerest.csproj",
        "enableDebugging": true
    }
}

```
