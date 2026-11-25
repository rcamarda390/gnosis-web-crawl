---
title: "AWS CodeConnections examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-connections_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CodeConnections examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-connections-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codestar-connections-code-examples-3.md
---

# AWS CodeConnections examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codestar-connections_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CodeConnections examples using AWS CLI: tag-resource.

## tag-resource

<a name="codestar-connections_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example associates a set of provided tags with a connection. Use this command to add or edit tags.

```
aws codestar-connections tag-resource \
    --resource-arn {{arn:aws:codestar-connections:us-west-2:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags {{Key=Project,Value=ProjectA}} {{Key=IscontainerBased,Value=true}}
```
This command produces no output.
For more information, see [Add tags to a connections resource](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-tag.html#connections-tag-add) in the *Developer Tools console User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="codestar-connections_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove AWS tags from a connections resource
The following untag-resource example removes a tag from the specified resource.

```
aws codestar-connections untag-resource \
    --resource-arn {{arn:aws:codestar-connections:us-west-2:123456789012:connection/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys {{Project}} {{ReadOnly}}
```
This command produces no output.
For more information, see [Remove tags from a connections resource](https://docs.aws.amazon.com/dtconsole/latest/userguide/connections-tag.html#connections-tag-delete) in the *Developer Tools console User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codestar-connections/untag-resource.html) in *AWS CLI Command Reference*.
