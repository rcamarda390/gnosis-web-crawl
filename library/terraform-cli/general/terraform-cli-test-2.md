---
title: "Command: test: Example: Test Directory Structure and Commands"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/test
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: test: Example: Test Directory Structure and Commands."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-test.md
---

# Command: test

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/test · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: test: Example: Test Directory Structure and Commands.

## Example: Test Directory Structure and Commands

The following directory structure represents an example directory tree for a Terraform module with tests and a setup module.

```
project/
|-- main.tf
|-- outputs.tf
|-- terraform.tf
|-- variables.tf
|-- tests/
|   |-- validations.tftest.hcl
|   |-- outputs.tftest.hcl
|-- testing/
    |-- setup/
        |-- main.tf
        |-- outputs.tf
        |-- terraform.tf
        |-- variables.tf
```

At the root directory of the project, there are some typical Terraform configuration files: main.tf, outputs.tf, terraform.tf, and variables.tf. The test files, validations.tftest.hcl and outputs.tftest.hcl, are within the default tests directory: tests.

In addition, a setup module for the tests exists within the testing directory.

In order to execute the tests you should run terraform test from the root configuration directory as if running terraform plan or terraform apply. Despite the actual test files being in the nested tests directory, Terraform executes from the main configuration directory.

Specific test files can be executed using the -filter option.

Linux, Mac OS, and UNIX:

```
terraform test -filter=tests/validations.tftest.hcl
```

PowerShell:

```
terraform test -filter='tests\validations.tftest.hcl'
```

Windows cmd.exe:

```
terraform test -filter=tests\validations.tftest.hcl
```

## Alternate Test Directories

In the above example the tests are in the default testing directory of tests. Test files can also be included directly within the main configuration directory:

```
project/
|-- main.tf
|-- outputs.tf
|-- terraform.tf
|-- variables.tf
|-- validations.tftest.hcl
|-- outputs.tftest.hcl
|-- testing/
    |-- setup/
        |-- main.tf
        |-- outputs.tf
        |-- terraform.tf
        |-- variables.tf
```

The location of the testing files does not affect the operation of terraform test. All references to, and absolute file paths within, the testing files should be relative to the main configuration directory.

You can also use the -test-directory argument to change the location of the testing files. For example, terraform test -test-directory=testing would instruct Terraform to load tests from the directory testing instead of tests.

The testing directory must be beneath the main configuration directory, but it can be nested many times.

> Note: Test files within the root configuration directory are always loaded, regardless of the -test-directory value.

We do not recommend changing the default test directory. The option for customization is included for configuration authors who may have included a tests submodule in their configuration before the terraform test command was released. In general, the default test directory of tests should always be used.
