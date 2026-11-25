---
title: "Debug containerized apps: dockerServerReadyAction object properties"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/debug-common.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Debug containerized apps: dockerServerReadyAction object properties."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-debug-common.md
---

# Debug containerized apps

> Source: https://code.visualstudio.com/docs/containers/debug-common.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Debug containerized apps: dockerServerReadyAction object properties.

## dockerServerReadyAction object properties

| Property | Description |
| --- | --- |
| action | The action to take when the pattern is found. Can be debugWithChrome or openExternally. |
| containerName | The container name to match the host port. |
| pattern | The regex pattern to look for in Debug console output. |
| uriFormat | The URI format to launch. |
| webRoot | The root folder from which web pages are served. Used only when action is set to debugWithChrome. |

## node object properties

> These properties are the same as those described in the [VS Code documentation](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) for attaching a debugger to Node.js applications. All properties passed in the node object will be passed on to the Node.js debug adaptor, even if not specifically listed below.

| Property | Description | Default |
| --- | --- | --- |
| port | Optional. The debug port to use. | 9229 |
| address | Optional. TCP/IP address of the debug port. |
| sourceMaps | Optional. Enable source maps by setting this to true. |
| outFiles | Optional. Array of glob patterns for locating generated JavaScript files. |
| autoAttachChildProcesses | Optional. Track all subprocesses of debuggee and automatically attach to those that are launched in debug mode. |
| timeout | Optional. When restarting a session, give up after this number of milliseconds. |
| stopOnEntry | Optional. Break immediately when the program launches. |
| localRoot | Optional. VS Code's root directory. | The root workspace folder. |
| remoteRoot | Optional. Node's root directory within the container. | /usr/src/app |
| smartStep | Optional. Try to automatically step over code that doesn't map to source files. |
| skipFiles | Optional. Automatically skip files covered by these glob patterns. |
| trace | Optional. Enable diagnostic output. |

## python object properties

| Property | Description | Default |
| --- | --- | --- |
| host | The host for remote debugging. | |
| port | The port for remote debugging. | 5678 |
| pathMappings | Maps the project path between local machine and remote host.  | |
| projectType | The type of your Python project, flask for Flask projects, django for Django, fastapi for FastAPI, and general for others. The project type will be used to set the port and commands used for debugging. |
| justMyCode | Debug only user-written code. | |
| django | Django debugging. | false |
| jinja | Jinja template debugging (such as Flask). | false |

## netCore object properties

> Properties passed in the netCore object are generally passed on to the .NET debug adaptor, even if not specifically listed below. The complete list of debugger properties is in the [OmniSharp VS Code extension documentation](https://github.com/OmniSharp/omnisharp-vscode/blob/master/debugger-launchjson.md).

| Property | Description |
| --- | --- |
| appProject | The .NET project (.csproj, .fsproj, etc.) to debug. |

## Next steps

Read on to learn more about:

- [Debugging Node.js within containers](https://code.visualstudio.com/docs/containers/debug-node.md)
- [Debugging Python within containers](https://code.visualstudio.com/docs/containers/debug-python.md)
- [Debugging .NET within containers](https://code.visualstudio.com/docs/containers/debug-netcore.md)
- [Debugging with Docker Compose](by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md)
- [Troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-containers-troubleshooting.md)
