---
title: "Web Extensions: Test your web extension in a browser using @vscode/test-web"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/web-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Web Extensions: Test your web extension in a browser using @vscode/test-web."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions-7.md
---

# Web Extensions

> Source: https://code.visualstudio.com/api/extension-guides/web-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Web Extensions: Test your web extension in a browser using @vscode/test-web.

## Test your web extension in a browser using @vscode/test-web

The [@vscode/test-web](https://github.com/microsoft/vscode-test-web) node module offers a CLI and API to test a web extension in a browser.

The node module contributes an npm binary vscode-test-web that can open VS Code for the Web from the command line:

* It downloads the web bits of VS Code into .vscode-test-web.
* Starts a local server on localhost:3000.
* Opens a browser (Chromium, Firefox, or Webkit).

You can run it from command line:

```bash
npx @vscode/test-web --extensionDevelopmentPath=$extensionFolderPath $testDataPath
```

Or better, add @vscode/test-web as a development dependency to your extension and invoke it in a script:

```json
  "devDependencies": {
    "@vscode/test-web": "*"
  },
  "scripts": {
    "open-in-browser": "vscode-test-web --extensionDevelopmentPath=. ."
  }
```

Check the [@vscode/test-web README](https://www.npmjs.com/package/@vscode/test-web) for more CLI options:

|Option|Argument Description|
|-----|-----|
| --browserType | The browser to launch: chromium (default), firefox or webkit |
| --extensionDevelopmentPath | A path pointing to an extension under development to include. |
| --extensionTestsPath |  A path to a test module to run. |
| --permission|  Permission granted to the opened browser: e.g. clipboard-read, clipboard-write.<br>See [full list of options](https://playwright.dev/docs/api/class-browsercontext#browser-context-grant-permissions). Argument can be provided multiple times.  |
| --folder-uri | URI of the workspace to open VS Code on. Ignored when folderPath is provided |
| --extensionPath | A path pointing to a folder containing additional extensions to include.<br>Argument can be provided multiple times. |
| folderPath |  A local folder to open VS Code on.<br>The folder content will be available as a virtual file system and opened as workspace. |

The web bits of VS Code are downloaded to a folder .vscode-test-web. You want to add this to your .gitignore file.

## Test your web extension in vscode.dev

Before you publish your extension for everyone to use on VS Code for the Web, you can verify how your extension behaves in the actual [vscode.dev](https://vscode.dev) environment.

To see your extension on vscode.dev, you first need to host it from your machine for vscode.dev to download and run.

First, you'll need to [install mkcert](https://github.com/FiloSottile/mkcert#installation).

Then, generate the localhost.pem and localhost-key.pem files into a location you won't lose them (for example $HOME/certs):

```
$ mkdir -p $HOME/certs
$ cd $HOME/certs
$ mkcert -install
$ mkcert localhost
```

vscode.dev is [cross-origin isolated](https://developer.mozilla.org/docs/Web/API/Window/crossOriginIsolated), so some extension resources served from localhost, including extension icons and classic worker scripts, require the Cross-Origin-Resource-Policy: cross-origin header. Without this header, icons fail to load (the console shows ERR_BLOCKED_BY_RESPONSE.NotSameOriginAfterDefaultedToSameOriginByCoep), and browser-based language servers that run in web workers might not start. The --cors option of serve doesn't add this header, so create a serve.json file in your extension folder:

```json
{
  "headers": [
    {
      "source": "**/*",
      "headers": [
        {
          "key": "Cross-Origin-Resource-Policy",
          "value": "cross-origin"
        }
      ]
    }
  ]
}
```

Then, from your extension's path, start an HTTP server by running npx serve:
