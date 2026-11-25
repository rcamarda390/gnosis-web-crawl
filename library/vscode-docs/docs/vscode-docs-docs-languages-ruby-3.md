---
title: "Ruby in Visual Studio Code: Run and debug tests"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/ruby.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Ruby in Visual Studio Code: Run and debug tests."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby-4.md
---

# Ruby in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/ruby.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Ruby in Visual Studio Code: Run and debug tests.

## Run and debug tests

The Ruby LSP extension integrates with the VS Code Testing view to discover, run, debug, and measure coverage for Ruby tests.

Ruby LSP includes built-in support for Minitest and Test Unit. In Rails projects, the Ruby LSP Rails add-on provides support for ActiveSupport::TestCase. Other test frameworks, such as RSpec, require a compatible Ruby LSP add-on.

To discover and run tests:

1. Open the Testing view (kb(workbench.view.testing)).
2. Expand the test tree to discover tests in your workspace.
3. Select the run button next to a test, test group, or file. You can also use the test CodeLens actions in the editor.

The Testing view provides the following test profiles:

* Run runs the selected tests and displays their results in the Test Results panel.
* Run in Terminal runs the selected tests in a terminal configured by Ruby LSP.
* Debug starts a debugging session for the selected tests.
* Coverage runs the tests with coverage enabled and displays coverage information in the editor.

Ruby LSP discovers test files that follow common Ruby conventions. Test files must be in a test, spec, or features directory and use a supported file name, such as *_test.rb, test_*.rb, or *_spec.rb. Tests defined dynamically through metaprogramming might not appear until you run their test file.

For framework support, discovery limitations, and customization options, see the [Ruby LSP Test Explorer documentation](https://shopify.github.io/ruby-lsp/test_explorer).

To add tests with optional AI assistance, [follow the test-writing workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) using your repository's existing framework and helpers. Keep its Minitest assertions or RSpec matchers, for example, rather than changing frameworks to use generated tests.

## Debugging

The Ruby LSP extension supports debugging using the debug gem (Ruby's official debugger). Alternatively, developers can
also install the [VS Code RDBG](https://marketplace.visualstudio.com/items?itemName=KoichiSasada.vscode-rdbg) extension
to get debugging functionality.

The following documentation is for the Ruby LSP's debugger client. Please refer to [RDBG's README](https://github.com/ruby/vscode-rdbg)
for instructions on how to configure it.

## Debugging tests

The Ruby LSP adds CodeLens buttons on top of unit tests that enable you to run examples in the Test Explorer, run them
in a new terminal or launch the debugger. For these uses, no configuration is required.

Test running code lenses
