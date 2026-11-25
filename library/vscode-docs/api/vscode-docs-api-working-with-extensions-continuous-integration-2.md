---
title: "Continuous Integration: Azure Pipelines automated publishing"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/continuous-integration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Continuous Integration: Azure Pipelines automated publishing."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration-3.md
---

# Continuous Integration

> Source: https://code.visualstudio.com/api/working-with-extensions/continuous-integration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Continuous Integration: Azure Pipelines automated publishing.

## Azure Pipelines automated publishing

1. Set up VSCE_PAT as a secret variable using the [Azure DevOps secrets instructions](https://learn.microsoft.com/azure/devops/pipelines/process/variables?tabs=classic%2Cbatch#secret-variables).
2. Install vsce as a devDependencies (npm install @vscode/vsce --save-dev).
3. Declare a deploy script in package.json without the PAT (by default, vsce will use the VSCE_PAT environment variable as the Personal Access Token).

```json
"scripts": {
  "deploy": "vsce publish"
}
```

4. Configure the CI so the build will also run when tags are created:

```yaml
trigger:
  branches:
    include:
    - main
  tags:
    include:
    - refs/tags/v*
```

5. Add a publish step in azure-pipelines.yml that calls npm run deploy with the secret variable.

```yaml
- bash: |
    echo ">>> Publish"
    npm run deploy
  displayName: Publish
  condition: and(succeeded(), startsWith(variables['Build.SourceBranch'], 'refs/tags/'), eq(variables['Agent.OS'], 'Linux'))
  env:
    VSCE_PAT: $(VSCE_PAT)
```

The [condition](https://learn.microsoft.com/azure/devops/pipelines/process/conditions) property tells the CI to run the publish step only in certain cases.

In our example, the condition has three checks:

- succeeded() - Publish only if the tests pass.
- startsWith(variables['Build.SourceBranch'], 'refs/tags/') - Publish only if a tagged (release) build.
- eq(variables['Agent.OS'], 'Linux') - Include if your build runs on multiple agents (Windows, Linux, etc.). If not, remove that part of the condition.

Since VSCE_PAT is a secret variable, it is not immediately usable as an environment variable. Thus, we need to explicitly map the environment variable VSCE_PAT to the secret variable.

## GitHub Actions

You can also configure GitHub Actions to run your extension CI. In headless Linux CI machines xvfb is required to run VS Code, so if Linux is the current OS run the tests in an Xvfb enabled environment:

```yaml
on:
  push:
    branches:
      - main

jobs:
  build:
    strategy:
      matrix:
        os: [macos-latest, ubuntu-latest, windows-latest]
    runs-on: $\{{ matrix.os }}
    steps:
    - name: Checkout
      uses: actions/checkout@v4
    - name: Install Node.js
      uses: actions/setup-node@v4
      with:
        node-version: 22.x
    - run: npm install
    - run: xvfb-run -a npm test
      if: runner.os == 'Linux'
    - run: npm test
      if: runner.os != 'Linux'
```

## GitHub Actions automated publishing

1. Set up VSCE_PAT as an encrypted secret using the [GitHub Actions secrets instructions](https://docs.github.com/actions/security-guides/encrypted-secrets#creating-encrypted-secrets-for-a-repository).
2. Install vsce as a devDependencies (npm install @vscode/vsce --save-dev).
3. Declare a deploy script in package.json without the PAT.

```json
"scripts": {
  "deploy": "vsce publish"
}
```

4. Configure the CI so the build will also run when tags are created:

```yaml
on:
  push:
    branches:
    - main
  release:
    types:
    - created
```

5. Add a publish job to the pipeline that calls npm run deploy with the secret variable.

```yaml
- name: Publish
  if: success() && startsWith(github.ref, 'refs/tags/') && matrix.os == 'ubuntu-latest'
  run: npm run deploy
  env:
    VSCE_PAT: $\{{ secrets.VSCE_PAT }}
```

The [if](https://docs.github.com/actions/using-workflows/workflow-syntax-for-github-actions#jobsjob_idif) property tells the CI to run the publish step only in certain cases.

In our example, the condition has three checks:

- success() - Publish only if the tests pass.
- startsWith(github.ref, 'refs/tags/') - Publish only if a tagged (release) build.
- matrix.os == 'ubuntu-latest' - Include if your build runs on multiple agents (Windows, Linux, etc.). If not, remove that part of the condition.
