---
title: "Command: plan: Planning Options (cont. 1)"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: plan: Planning Options (cont. 1)."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-plan.md
  - by-subject/terraform-cli/general/terraform-cli-plan-2.md
  - by-subject/terraform-cli/general/terraform-cli-plan-4.md
---

# Command: plan

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/plan · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: plan: Planning Options (cont. 1).

## Planning Options (cont. 1)

  Note: Use -target=ADDRESS in exceptional circumstances only, such as recovering from mistakes or working around Terraform limitations. Refer to Resource Targeting for more details.
* -var 'NAME=VALUE' - Sets a value for a single
  input variable declared in the
  root module of the configuration. Use this option multiple times to set
  more than one variable. Refer to
  Input Variables on the Command Line for more information.
* -var-file=FILENAME - Sets values for potentially many
  input variables declared in the
  root module of the configuration, using definitions from a
  "tfvars" file.
  Use this option multiple times to include values from more than one file.

There are several other ways to set values for input variables in the root
module, aside from the -var and -var-file options. Refer to
Assigning Values to Root Module Variables for more information.

## Input Variables on the Command Line

You can use the -var command line option to specify values for
input variables declared in your
root module.

However, to do so will require writing a command line that is parsable both
by your chosen command line shell *and* Terraform, which can be complicated
for expressions involving lots of quotes and escape sequences. In most cases
we recommend using the -var-file option instead, and write your actual values
in a separate file so that Terraform can parse them directly, rather than
interpreting the result of your shell's parsing.

Warning: Terraform will error if you include a space before or after the equals sign (e.g., -var "length = 2").

To use -var on a Unix-style shell on a system like Linux or macOS we
recommend writing the option argument in single quotes ' to ensure the
shell will interpret the value literally:

```
terraform plan -var 'name=value'
```

If your intended value also includes a single quote then you'll still need to
escape that for correct interpretation by your shell, which also requires
temporarily ending the quoted sequence so that the backslash escape character
will be significant:

```
terraform plan -var 'name=va'\''lue'
```

When using Terraform on Windows, we recommend using the Windows Command Prompt
(cmd.exe). When you pass a variable value to Terraform from the Windows
Command Prompt, use double quotes " around the argument:

```
terraform plan -var "name=value"
```

If your intended value includes literal double quotes then you'll need to
escape those with a backslash:

```
terraform plan -var "name=va\"lue"
```

PowerShell on Windows cannot correctly pass literal quotes to external programs,
so we do not recommend using Terraform with PowerShell when you are on Windows.
Use Windows Command Prompt instead.

## Input Variables on the Command Line (cont. 1)

The appropriate syntax for writing the variable value is different depending
on the variable's type constraint.
The primitive types string, number, and bool all expect a direct string
value with no special punctuation except that required by your shell, as
shown in the above examples. For all other type constraints, including list,
map, and set types and the special any keyword, you must write a valid
Terraform language expression representing the value, and write any necessary
quoting or escape characters to ensure it will pass through your shell
literally to Terraform. For example, for a list(string) type constraint:

```
# Unix-style shell
terraform plan -var 'name=["a", "b", "c"]'

# Windows Command Prompt (do not use PowerShell on Windows)
terraform plan -var "name=[\"a\", \"b\", \"c\"]"
```

Similar constraints apply when setting input variables using environment
variables. For more information on the various methods for setting root module
input variables, see
Assigning Values to Root Module Variables.
