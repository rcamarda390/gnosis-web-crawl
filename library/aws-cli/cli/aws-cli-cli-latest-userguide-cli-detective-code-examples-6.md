---
title: "Detective examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Detective examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-5.md
---

# Detective examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Detective examples using AWS CLI: tag-resource.

## tag-resource

<a name="detective_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To assign a tag to a resource
The following tag-resource example assigns a value for the Department tag to the specified behavior graph.

```
aws detective tag-resource \
    --resource-arn {{arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899}} \
    --tags '{{{"Department":"Finance"}}}'
```
This command produces no output.
For more information, see [Managing tags for a behavior graph](https://docs.aws.amazon.com/detective/latest/userguide/graph-tags.html) in the *Amazon Detective Administration Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="detective_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag value from a resource
The following untag-resource example removes the Department tag from the specified behavior graph.

```
aws detective untag-resource \
    --resource-arn {{arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899}} \
    --tag-keys {{"Department"}}
```
This command produces no output.
For more information, see [Managing tags for a behavior graph](https://docs.aws.amazon.com/detective/latest/userguide/graph-tags.html) in the *Amazon Detective Administration Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/untag-resource.html) in *AWS CLI Command Reference*.
