---
title: "Ruby in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/ruby.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Ruby in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby-2.md
---

# Ruby in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/ruby.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Ruby in Visual Studio Code.

[Ruby](https://www.ruby-lang.org) is a dynamic, open-source programming language known for its simplicity and productivity. With an expressive and elegant syntax, part of the Ruby philosophy is to make developers happy. It is often used for web development with a range of different frameworks, and for scripting, allowing for fast iterations when building prototypes.

This topic goes into detail about setting up and using Ruby within Visual Studio Code, with the
[Ruby LSP](https://marketplace.visualstudio.com/items?itemName=Shopify.ruby-lsp) extension.

Ruby extension banner

## Install Ruby through a version manager

While Ruby is installed by default on some operating systems (such as macOS and some distributions of Linux), we recommend using a version manager to access newer versions of Ruby such as [rbenv](https://github.com/rbenv/rbenv) on macOS and Linux and [rbenv on Windows](https://github.com/RubyMetric/rbenv-for-windows). Follow the [installation guidance](https://github.com/rbenv/rbenv#installation) for your platform.

>Note: As with installing any new toolset on your machine, you'll want to make sure to restart your terminal/Command Prompt and VS Code instances to use the updated toolset location in your platform's PATH variable.

## Install the Ruby LSP extension in VS Code

You can find and install the Ruby LSP extension from within VS Code via the Extensions view
(kb(workbench.view.extensions)) and searching for 'Ruby LSP'.

Ruby LSP extension in the Extensions view

We'll discuss many of Ruby LSP features in this topic but you can also refer to the extension's [documentation](https://shopify.github.io/ruby-lsp) and [repository](https://github.com/Shopify/ruby-lsp).

## Check your installation

After installing, check the language status item in the Status Bar to see the status of the Ruby LSP server. If the version manager has been configured, it should display the right Ruby version for your project. The server status should display starting or running, but not error.

Ruby LSP language status center

The extension generates a .ruby-lsp folder automatically with a custom bundle that includes the language server gem ruby-lsp. No configuration should be required.

By default, the extension tries to automatically detect the Ruby version manager you're using and use the right versions and paths accordingly. If you want to customize that behavior, set the following configuration in your user [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md):

```json
{
  "rubyLsp.rubyVersionManager": {
    "identifier": "rbenv"
  }
}
```

The extension will automatically try to update the ruby-lsp language server gem periodically; if you want to force that to happen, use the Command Palette (kb(workbench.action.showCommands)) to execute Ruby LSP: Update language server gem.

If you have any problems, see [troubleshooting](https://shopify.github.io/ruby-lsp/troubleshooting.html) for next steps.

## Navigation and IntelliSense

The Ruby LSP provides several navigation and IntelliSense related features, such as go to definition, hover, workspace
symbol, document symbol, completion and signature help.

<video src="images/ruby/navigation.mp4" placeholder="images/ruby/navigation-placeholder.png" autoplay loop controls
    muted title="Demo of navigation and intellisense features">
    Sorry, your browser doesn't support HTML 5 video.
</video>

To learn more about moving quickly through your source code with VS Code, check out [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md).

## Inlay hints

Ruby LSP is able to display useful information about inferred or implicit values in your code. In the example below, you can see StandardError being shown as the implicit exception class being rescued in an empty rescue call.

Ruby program with inlay hints displayed

While inlay hints can be helpful for understanding your code, you can also disable the feature via the Editor > Inlay Hints: Enabled setting (setting(editor.inlayHints.enabled)) or use the following to disable this feature only for Ruby LSP:

```json
"rubyLsp.enabledFeatures": {
    "inlayHint": false,
}
```
