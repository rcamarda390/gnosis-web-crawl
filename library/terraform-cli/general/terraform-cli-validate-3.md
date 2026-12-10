---
title: "Command: validate: JSON Output Format (cont. 4)"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/validate
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: validate: JSON Output Format (cont. 4)."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-validate.md
  - by-subject/terraform-cli/general/terraform-cli-validate-2.md
---

# Command: validate

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/validate · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: validate: JSON Output Format (cont. 4).

## JSON Output Format (cont. 4)

  + context (string): An optional summary of the root context of the
    diagnostic. For example, this might be the resource block containing the
    expression which triggered the diagnostic. For some diagnostics this
    information is not available, and then this property will be null.
  + code (string): A snippet of Terraform configuration including the
    source of the diagnostic. This can be multiple lines and may include
    additional configuration source code around the expression which
    triggered the diagnostic.
  + start_line (number): A one-based line count representing the position
    in the source file at which the code excerpt begins. This is not
    necessarily the same value as range.start.line, as it is possible for
    code to include one or more lines of context before the source of the
    diagnostic.
  + highlight_start_offset (number): A zero-based character offset into the
    code string, pointing at the start of the expression which triggered
    the diagnostic.
  + highlight_end_offset (number): A zero-based character offset into the
    code string, pointing at the end of the expression which triggered the
    diagnostic.
  + values (array of objects): Contains zero or more expression values
    which may be useful in understanding the source of a diagnostic in a
    complex expression. These expression value objects are described below.

## Source Position

A source position object, as used in the range property of a diagnostic
object, has the following properties:

* byte (number): A zero-based byte offset into the indicated file.
* line (number): A one-based line count for the line containing the relevant
  position in the indicated file.
* column (number): A one-based count of *Unicode characters* from the start
  of the line indicated in line.

A start position is inclusive while an end position is exclusive. The
exact positions used for particular error messages are intended for human
interpretation only.

## Expression Value

An expression value object gives additional information about a value which is
part of the expression which triggered the diagnostic. This is especially
useful when using for_each or similar constructs, in order to identify
exactly which values are responsible for an error. The object has two properties:

* traversal (string): An HCL-like traversal string, such as
  var.instance_count. Complex index key values may be elided, so this will
  not always be valid, parseable HCL. The contents of this string are intended
  to be human-readable.
* statement (string): A short English-language fragment describing the value
  of the expression when the diagnostic was triggered. The contents of this
  string are intended to be human-readable and are subject to change in future
  versions of Terraform.
