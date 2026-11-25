---
title: "DAX examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DAX examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-7.md
---

# DAX examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DAX examples using AWS CLI: untag-resource.

## untag-resource

<a name="dax_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a DAX resource
The following untag-resource example removes the tag with the specified key name from a DAX cluster.

```
aws dax untag-resource  \
    --resource-name {{arn:aws:dax:us-west-2:123456789012:cache/daxcluster}} \
    --tag-keys="ClusterUsage"
```
Output:

```
{
    "Tags": []
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html#DAX.management.tagging) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/untag-resource.html) in *AWS CLI Command Reference*.
