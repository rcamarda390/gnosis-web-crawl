---
title: "Using Vue in Visual Studio Code: IntelliSense"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/vuejs-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Using Vue in Visual Studio Code: IntelliSense."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-vuejs-tutorial.md
---

# Using Vue in Visual Studio Code

> Source: https://code.visualstudio.com/docs/nodejs/vuejs-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Using Vue in Visual Studio Code: IntelliSense.

## IntelliSense

As you start typing in App.vue, you'll see smart suggestions or completions both for HTML and CSS but also for Vue.js specific items like declarations (v-bind, v-for) in the Vue template section:

Vue.js suggestions

and Vue properties such as computed in the scripts section:

Vue.js JavaScript suggestions

### Go to Definition, Peek definition

The Vue - Official extension in VS Code enhances the Vue.js development experience by providing language service features such as type definitions. You can access these features using:

- Go to Definition (kb(editor.action.revealDefinition)): Navigate directly to the type definition in your code.
- Peek Definition (kb(editor.action.peekDefinition)): View the type definition inline without leaving your current context.

To use Peek Definition, follow these steps:
1. Place the cursor over App.
2. Right-click, hover over Peek in the context menu, and select Peek Definition.
3. A [Peek window](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) will open, displaying the App definition from App.js.

Vue.js peek definition

Press kbstyle(Escape) to close the Peek window.

## Hello World

Let's update the sample application to render "Hello World!". In App.vue replace the HelloWorld component msg custom attribute text with "Hello World!".

```html
<template>
  <header>
    <img alt="Vue logo" class="logo" src="./assets/logo.svg" width="125" height="125" />

    <div class="wrapper">
      <HelloWorld msg="Hello World!" />
    </div>
  </header>

  <main>
    <TheWelcome />
  </main>
</template>
```

Once you save the App.vue file (kb(workbench.action.files.save)), Vite's [Hot Module Replacement (HMR)](https://vite.dev/guide/features.html#hot-module-replacement) feature will instantly reflect the updates in the browser, and you'll see "Hello World!". Keep the server running as we move on to learn about Vue.js client-side debugging.

>Tip: VS Code supports Auto Save, which by default saves your files after a delay. Check the Auto Save option in the File menu to turn on Auto Save or directly configure the files.autoSave user [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

hello world

## Linting

Linters analyze your source code and can warn you about potential problems before you run your application. The Vue ESLint plugin ([eslint-plugin-vue](https://eslint.vuejs.org/)) checks for Vue.js specific syntax errors, which are shown in the editor as red squiggles and are also displayed in the Problems panel (View > Problems kb(workbench.actions.view.problems)).

Below you can see an error when the Vue linter detects more than one root element in a template:

Vue linting

## Debugging

You can debug client side Vue.js code with the built-in JavaScript debugger. Follow this [conversation](https://github.com/vitejs/vite/discussions/4065#discussioncomment-1359932) to use Vite/Vue.js 3 project with VS Code using Microsoft Edge.

For Vue CLI, which is [now in maintenance mode](https://vuejs.org/guide/scaling-up/tooling#vue-cli), check out [Vue.js debugging in VS Code](https://github.com/microsoft/vscode-recipes/tree/main/vuejs-cli) recipe on the VS Code debugging [recipes](https://github.com/microsoft/vscode-recipes) site to learn more.

Another popular tool for debugging Vue.js is the [vue-devtools](https://devtools.vuejs.org/) plug-in, which can be used regardless of the environment.

## Other extensions

- Search in the Extensions view (kb(workbench.view.extensions)) by typing _vue_ to find other Vue extensions.

Vue.js extensions

- Extensions like [Vue VS Code Snippets](https://marketplace.visualstudio.com/items?itemName=sdras.vue-vscode-snippets) can be handy for Vue snippets.

Vue VS Code Snippets

- There are also Extension Packs, which bundle extensions that other people have found useful for Vue.js development.

Vue.js Extension Pack
