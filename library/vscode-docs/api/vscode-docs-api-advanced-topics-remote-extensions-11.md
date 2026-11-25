---
title: "Supporting Remote Development and GitHub Codespaces: Use the message passing API for dynamic webview content"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Supporting Remote Development and GitHub Codespaces: Use the message passing API for dynamic webview content."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-10.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-12.md
---

# Supporting Remote Development and GitHub Codespaces

> Source: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supporting Remote Development and GitHub Codespaces: Use the message passing API for dynamic webview content.

## Use the message passing API for dynamic webview content

The VS Code webview includes a [message passing](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) API that allows you to dynamically update your webview content without the use of a local web server. Even if your extension is running some local web services that you want to interact with to update webview content, you can do this from the extension itself rather than directly from your HTML content.

This is an important pattern for Remote Development and GitHub Codespaces to ensure your webview code works in both VS Code and the Codespaces browser-based editor.

Why message passing instead of a localhost web server?

The alternate pattern is to serve up web content in an iframe or have webview content directly interact with a localhost server. Unfortunately, by default, localhost inside a webview will resolve to a developer's local machine. This means that for a remotely running workspace extension, the webviews it creates would not be able to access local servers spawned by the extension. Even if you use the IP of the machine, the ports you are connecting to will typically be blocked by default in a cloud VM or a container. Even if this worked in VS Code, it would not work in the Codespaces browser-based editor.

Here's an illustration of the problem when using the Remote - SSH extension, but the problem also exists for Dev Containers and GitHub Codespaces:

Webview problem

If possible, you should avoid doing this since it complicates your extension significantly. [Message passing](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) API can enable the same type of user experience without these types of headaches. The extension itself will be running in VS Code Server on the remote side, so it can transparently interact with any web servers your extension starts up as a result of any messages passed to it from the webview.

## Workarounds for using localhost from a webview

If you can't use the [message passing](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) API for some reason, there are two options that will work with the Remote Development and GitHub Codespaces extensions in VS Code.

Each option allows webview content to route through the same channel VS Code uses to talk to VS Code Server. For example, if we update the illustration in the previous section for Remote - SSH, you would have this:

Webview Solution

## Option 1 - Use asExternalUri

VS Code 1.40 introduced the vscode.env.asExternalUri API to allow extensions to forward local http and https requests remotely in a programmatic way. You can use this same API to forward requests to localhost web servers from the webview when your extension is running in VS Code.

Use the API to get a full URI for the iframe and add it to your HTML. You will also need to enable scripts in your webview and add a CSP to your HTML content.

```typescript
// Use asExternalUri to get the URI for the web server
const dynamicWebServerPort = await getWebServerPort();
const fullWebServerUri = await vscode.env.asExternalUri(
        vscode.Uri.parse(`http://localhost:${dynamicWebServerPort}`)
    );

// Create the webview
const panel = vscode.window.createWebviewPanel(
    'asExternalUriWebview',
    'asExternalUri Example',
    vscode.ViewColumn.One, {
        enableScripts: true
    });

const cspSource = panel.webview.cspSource;
panel.webview.html = `<!DOCTYPE html>
        <head>
            <meta
                http-equiv="Content-Security-Policy"
                content="default-src 'none'; frame-src ${fullWebServerUri} ${cspSource} https:; img-src ${cspSource} https:; script-src ${cspSource}; style-src ${cspSource};"
            />
        </head>
        <body>
        <!-- All content from the web server must be in an iframe -->
        <iframe src="${fullWebServerUri}">
    </body>
    </html>`;
```

Note that any HTML content served up in the iframe in the example above needs to use relative pathing rather than hard coding localhost.
