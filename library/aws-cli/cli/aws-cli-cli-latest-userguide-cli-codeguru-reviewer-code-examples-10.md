---
title: "CodeGuru Reviewer examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeguru-reviewer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeGuru Reviewer examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeguru-reviewer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codeguru-reviewer-code-examples-9.md
---

# CodeGuru Reviewer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codeguru-reviewer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeGuru Reviewer examples using AWS CLI: untag-resource.

## untag-resource

<a name="codeguru-reviewer_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To untag an associated repository
The following untag-resource example removes two tags with keys "Secret" and "Team" from an associated repository.

```
aws codeguru-reviewer untag-resource \
    --resource-arn {{arn:aws:codeguru-reviewer:us-west-2:123456789012:association:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys {{Status}} {{Team}}
```
This command produces no output.
For more information, see [Remove tags from a CodeGuru Reviewer associated repository (AWS CLI)](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/how-to-tag-associated-repository-remove-cli.html) in the *Amazon CodeGuru Reviewer User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codeguru-reviewer/untag-resource.html) in *AWS CLI Command Reference*.
