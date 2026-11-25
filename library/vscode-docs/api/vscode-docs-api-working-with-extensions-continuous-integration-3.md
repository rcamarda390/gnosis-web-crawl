---
title: "Continuous Integration: GitLab CI"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/continuous-integration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Continuous Integration: GitLab CI."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-continuous-integration-2.md
---

# Continuous Integration

> Source: https://code.visualstudio.com/api/working-with-extensions/continuous-integration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Continuous Integration: GitLab CI.

## GitLab CI

GitLab CI can be used to test and publish the extension in headless Docker containers. This can be done by pulling a preconfigured Docker image, or installing xvfb and the libraries required to run Visual Studio Code during the pipeline.

```yaml
image: node:22-bookworm

before_script:
  - npm install

test:
  script:
    - |
      apt update
      apt install -y libasound2 libgbm1 libgtk-3-0 libnss3 xvfb
      xvfb-run -a npm run test
```

### GitLab CI automated publishing

1. Set up VSCE_PAT as a masked variable using the [GitLab CI documentation](by-subject/gitlab/ci/gitlab-ci-variables.md).
2. Install vsce as a devDependencies (npm install @vscode/vsce --save-dev).
3. Declare a deploy script in package.json without the PAT.

```json
"scripts": {
  "deploy": "vsce publish"
}
```

4. Add a deploy job that calls npm run deploy with the masked variable which will only trigger on tags.

```yaml
deploy:
  only:
    - tags
  script:
    - npm run deploy
```

## Common questions

### Can I use Yarn or other package managers for continuous integration?

All of the above examples refer to a project built with [npm](https://www.npmjs.com/), but can be adapted to use [Yarn](https://yarnpkg.com/), [pnpm](https://pnpm.io/), [Grunt](https://gruntjs.com/), [Gulp](https://gulpjs.com/), or any other JavaScript build tool. When using Yarn, pass the --yarn flag to vsce publish (for example, in your "deploy" script) so vsce packages dependencies using Yarn.
