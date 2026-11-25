---
title: "Python testing in Visual Studio Code: unittest configuration settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python testing in Visual Studio Code: unittest configuration settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-testing-5.md
---

# Python testing in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python testing in Visual Studio Code: unittest configuration settings.

## unittest configuration settings

| Unittest setting<br/>(python.testing.) | Default | Description |
| --- | --- | --- |
| unittestEnabled | false | Specifies whether unittest is enabled as the test framework. The equivalent setting for pytest should be disabled. |
| unittestArgs | ["-v", "-s", ".", "-p", "*test*.py"] | Arguments to pass to unittest, where each element that's separated by a space is a separate item in the list. See below for a description of the defaults. |

The default arguments for unittest are as follows:

- -v sets default verbosity. Remove this argument for simpler output.
- -s . specifies the starting directory for discovering tests. If you have tests in a "test" folder, change the argument to -s test (meaning "-s", "test" in the arguments array).
- -p *test*.py is the discovery pattern used to look for tests. In this case, it's any .py file that includes the word "test". If you name test files differently, such as appending "\_test" to every filename, then use a pattern like *_test.py in the appropriate argument of the array.

To stop a test run on the first failure, add the fail fast option "-f" to the arguments array.

See [unittest command-line interface](by-subject/python/3/python-3-library-unittest.md) for the full set of available options.

## pytest configuration settings

| pytest setting<br/>(python.testing.) | Default | Description |
| --- | --- | --- |
| pytestEnabled | false | Specifies whether pytest is enabled as the test framework. The equivalent setting for unittest should be disabled. |
| pytestPath | "pytest" | Path to pytest. Use a full path if pytest is located outside the current environment. |
| pytestArgs | [] | Arguments to pass to pytest, where each element that's separated by a space is a separate item in the list. See [pytest command-line options](https://docs.pytest.org/en/latest/reference/reference.html#command-line-flags). |

The default arguments for pytest are as follows:

- rootdir is dynamically adjusted based on the presence of a python.testing.cwd setting in your workspace.

You can also configure pytest using a pytest.ini file as described on [pytest Configuration](https://docs.pytest.org/en/latest/reference/customize.html).

> [!Note]
> If you have the pytest-cov coverage module installed, VS Code doesn't stop at breakpoints while debugging because pytest-cov is using the same technique to access the source code being run. To prevent this behavior, include --no-cov in pytestArgs when debugging tests, for example by adding "env": {"PYTEST_ADDOPTS": "--no-cov"} to your debug configuration. (See Debug Tests above about how to set up that launch configuration.) (For more information, see [Debuggers and PyCharm](https://pytest-cov.readthedocs.io/en/latest/debuggers.html) in the pytest-cov documentation.)

## IntelliSense settings

| IntelliSense setting<br/>(python.analysis.) | Default | Description |
| --- | --- | --- |
| inlayHints.pytestParameters | false | Whether to display inlay hints for pytest fixture argument types. Accepted values are true or false. |

## See also

- [Python environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) - Control which Python interpreter is used for editing and debugging.
- [Settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md) - Explore the full range of Python-related settings in VS Code.
