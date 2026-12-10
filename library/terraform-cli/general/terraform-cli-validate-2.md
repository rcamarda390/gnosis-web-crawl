---
title: "Command: validate: JSON Output Format (cont. 1)"
category: general
audience: agent
tags: ["terraform-cli"]
source_url: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/validate
last_reviewed: 2026-12-10
verified_against: "Terraform CLI v1.9.x command reference snapshot 2026-12-10"
task: "Use Command: validate: JSON Output Format (cont. 1)."
relates_to:
  - by-subject/terraform-cli/general/terraform-cli-validate.md
  - by-subject/terraform-cli/general/terraform-cli-validate-3.md
---

# Command: validate

> Source: https://developer.hashicorp.com/terraform/cli/v1.9.x/commands/validate · Verified against: Terraform CLI v1.9.x command reference snapshot 2026-12-10 · Last reviewed: 2026-12-10 · Task: Use Command: validate: JSON Output Format (cont. 1).

## JSON Output Format (cont. 1)

* valid (boolean): Summarizes the overall validation result, by indicating
  true if Terraform considers the current configuration to be valid or
  false if it detected any errors.
* error_count (number): A zero or positive whole number giving the count
  of errors Terraform detected. If valid is true then error_count will
  always be zero, because it is the presence of errors that indicates that
  a configuration is invalid.
* warning_count (number): A zero or positive whole number giving the count
  of warnings Terraform detected. Warnings do not cause Terraform to consider
  a configuration to be invalid, but they do indicate potential caveats that
  a user should consider and possibly resolve.
* diagnostics (array of objects): A JSON array of nested objects that each
  describe an error or warning from Terraform.

The nested objects in diagnostics have the following properties:

* severity (string): A string keyword, either "error" or
  "warning", indicating the diagnostic severity.

  The presence of errors causes Terraform to consider a configuration to be
  invalid, while warnings are just advice or caveats to the user which do not
  block working with the configuration. Later versions of Terraform may
  introduce new severity keywords, so consumers should be prepared to accept
  and ignore severity values they don't understand.
* summary (string): A short description of the nature of the problem that
  the diagnostic is reporting.

  In Terraform's usual human-oriented diagnostic messages, the summary serves
  as a sort of "heading" for the diagnostic, printed after the "Error:" or
  "Warning:" indicator.

## JSON Output Format (cont. 2)

  Summaries are typically short, single sentences, but can sometimes be longer
  as a result of returning errors from subsystems that are not designed to
  return full diagnostics, where the entire error message therefore becomes the
  summary. In those cases, the summary might include newline characters which
  a renderer should honor when presenting the message visually to a user.
* detail (string): An optional additional message giving more detail about
  the problem.

  In Terraform's usual human-oriented diagnostic messages, the detail provides
  the paragraphs of text that appear after the heading and the source location
  reference.

  Detail messages are often multiple paragraphs and possibly interspersed with
  non-paragraph lines, so tools which aim to present detail messages to the
  user should distinguish between lines without leading spaces, treating them
  as paragraphs, and lines with leading spaces, treating them as preformatted
  text. Renderers should then soft-wrap the paragraphs to fit the width of the
  rendering container, but leave the preformatted lines unwrapped.

  Some Terraform detail messages contain an approximation of bullet
  lists using ASCII characters to mark the bullets. This is not a
  contractural formatting convention, so renderers should avoid depending on
  it and should instead treat those lines as either paragraphs or preformatted
  text. Future versions of this format may define additional rules for other text conventions, but will maintain backward compatibility.
* range (object): An optional object referencing a portion of the configuration
  source code that the diagnostic message relates to. For errors, this will
  typically indicate the bounds of the specific block header, attribute, or
  expression which was detected as invalid.

## JSON Output Format (cont. 3)

  A source range is an object with a property filename which gives the
  filename as a relative path from the current working directory, and then
  two properties start and end which are both themselves objects
  describing source positions, as described below.

  Not all diagnostic messages are connected with specific portions of the
  configuration, so range will be omitted or null for diagnostic messages
  where it isn't relevant.
* snippet (object): An optional object including an excerpt of the
  configuration source code that the diagnostic message relates to.

  The snippet information includes:
