---
title: "MediaStore examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaStore examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-code-examples-4.md
---

# MediaStore examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaStore examples using AWS CLI: tag-resource.

## tag-resource

<a name="mediastore_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add tags to a container
The following tag-resource example adds tag keys and values to the specified container.

```
aws mediastore tag-resource \
    --resource {{arn:aws:mediastore:us-west-2:123456789012:container/ExampleContainer}} \
    --tags '{{[{"Key": "Region", "Value": "West"}, {"Key": "Environment", "Value": "Test"}]}}'
```
This command produces no output.
For more information, see [Best practices and strategies](https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html) in the *Tagging AWS Resources and Tag Editor User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="mediastore_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a container
The following untag-resource example removes the specified tag key and its associated value from a container.

```
aws mediastore untag-resource \
    --resource {{arn:aws:mediastore:us-west-2:123456789012:container/ExampleContainer}} \
    --tag-keys {{Region}}
```
This command produces no output.
For more information, see [Best practices and strategies](https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html) in the *Tagging AWS Resources and Tag Editor User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore/untag-resource.html) in *AWS CLI Command Reference*.
