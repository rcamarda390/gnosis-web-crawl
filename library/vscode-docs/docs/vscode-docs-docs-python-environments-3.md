---
title: "Python environments in VS Code: Troubleshoot environment discovery"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/environments.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python environments in VS Code: Troubleshoot environment discovery."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-environments-4.md
---

# Python environments in VS Code

> Source: https://code.visualstudio.com/docs/python/environments.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python environments in VS Code: Troubleshoot environment discovery.

## Troubleshoot environment discovery

| Symptom                              | Cause                                             | Solution                                                                |
| ------------------------------------ | ------------------------------------------------- | ----------------------------------------------------------------------- |
| Environment not listed               | Location not in search paths                      | Add the path to workspaceSearchPaths or globalSearchPaths           |
| Environment shows as "(broken)"      | Missing pyvenv.cfg or invalid Python executable | Recreate the environment or fix the broken files                        |
| Recently created environment missing | Discovery cache is stale                          | Run Refresh All Environment Managers                                |
| Conda environment not found          | Conda not detected                                | Ensure conda is in your PATH or install Conda                         |
| Settings not taking effect           | Wrong setting scope                               | Ensure workspaceSearchPaths is set at workspace level, not user level |

For advanced troubleshooting, run the Python Environment Tool (PET) directly to see raw discovery output:

1. Open the Command Palette
2. Run Python Environments: Run Python Environment Tool (PET) in Terminal...
3. Choose an option:
   * Find All Environments: runs pet find --verbose to list all discovered environments with detailed output
   * Resolve Environment...: enter a path to a Python executable to debug why a specific environment isn't being detected

Screenshot showing the VS Code terminal with verbose output from the Python Environment Tool, displaying a breakdown of search times by locator, environment counts by type, and discovered managers.

_PET verbose output shows exactly what environments are discovered and why._

Advanced troubleshooting is useful for the following scenarios:

## Troubleshoot environment discovery (cont. 1)

* You need to verify an environment is being detected
* You want to understand why an environment appears under a specific manager
* You're debugging path resolution issues
