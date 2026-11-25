---
title: "Python testing in Visual Studio Code: Debug tests (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python testing in Visual Studio Code: Debug tests (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-5.md
---

# Python testing in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python testing in Visual Studio Code: Debug tests (cont. 1).

## Debug tests (cont. 1)

```json
{
    "name": "Python: Debug Tests",
    "type": "debugpy",
    "request": "launch",
    "program": "${file}",
    "purpose": ["debug-test"],
    "console": "integratedTerminal",
    "justMyCode": false
}
```

If you have more than one configuration entry with "purpose": ["debug-test"], the first definition will be used since we currently don't support multiple definitions for this request type.

For more information on debugging or to understand how it works in VS Code, read the [Python debugging configurations](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md) and general VS Code [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) articles.

## Run tests in parallel

Support for running tests in parallel with pytest is available through the pytest-xdist package. Visit their [documentation](https://pytest-xdist.readthedocs.io/en/stable/), for more information on how to use pytest-xdist.

When xdist is enabled and no worker count is specified in the arguments, the number of workers is automatically optimized by the Python extension based on how many tests are selected in the Test Explorer.

## Django unit tests

The Python extension also offers support for discovering and running Django unit tests! You can get your Django tests discovered with only a few additional setup steps:

1. Set "python.testing.unittestEnabled": true, in your settings.json [file](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).
2. Add MANAGE_PY_PATH as an environment variable:
    1. Create a .env file at the root of your project.
    2. Add MANAGE_PY_PATH='<path-to-manage.py>' to the .env file, replacing <path-to-manage.py> with the path to your application's manage.py file.
        > Tip: you can copy the path by right-clicking on the file in the Explorer view and selecting Copy Path.
3. Add Django test arguments to "python.testing.unittestArgs": [] in the settings.json [file](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) as needed, and remove any arguments that are not compatible with Django.

> [!Note]
> By default, the Python extension looks for and loads .env files at the project root. If your .env file is not at the project root or you are using [VS Code variable substitution](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md), add "python.envFile": "${workspaceFolder}/<path-to-.env>" to your settings.json [file](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). This enables the Python extension to load the environment variables from this file when running and discovering tests. Get more info about [.env file support](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).

Navigate to the Testing view, and select the Refresh Tests button to have your Django tests displayed!

## Troubleshooting

If your Django unit tests are not showing in the Testing view, try the following troubleshooting steps:

- Search for error messages in the Python Output panel. They might provide a hint as to why your tests are not being discovered.
- Try to [run the Django tests in the terminal](https://docs.djangoproject.com/en/dev/topics/testing/overview/#running-tests). Then "translate" the same command into VS Code settings.
    For example, if you run python manage.py test --arg in the terminal, you would add MANAGE_PY_PATH='./manage.py' to a .env file, and set "python.testing.unittestArgs": [--arg] in the VS Code settings. Alternatively, you can also find the commands that are run by the Python extension in the Python Output panel.
- Use the absolute path to the manage.py file when setting the MANAGE_PY_PATH environment variable, if you initially used the relative path.

## Test commands

Below are all the supported commands for testing with the Python extension in VS Code. These are all found via the Command Palette:
