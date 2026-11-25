---
title: "CloudFront examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-44.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-46.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: tag-resource.

## tag-resource

<a name="cloudfront_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a CloudFront distribution
The following tag-resource example adds two tags to the specified CloudFront distribution.

```
aws cloudfront tag-resource \
    --resource {{arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE}} \
    --tags '{{Items=[{Key=Name,Value="Example name"},{Key=Project,Value="Example project"}]}}'
```
Instead of using command line arguments, you can provide the tags in a JSON file, as shown in the following example.

```
aws cloudfront tag-resource \
    --resource {{arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE}} \
    --tags {{file://tags.json}}
```
Contents of tags.json:

```
{
    "Items": [
        {
            "Key": "Name",
            "Value": "Example name"
        },
        {
            "Key": "Project",
            "Value": "Example project"
        }
    ]
}
```
This command produces no output.
For more information, see [Tag a CloudFront resource](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/tagging.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="cloudfront_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a CloudFront distribution
The following untag-resource example removes two tags from a CloudFront distribution by using command line arguments.

```
aws cloudfront untag-resource \
    --resource {{arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE}} \
    --tag-keys {{Items=Name,Project}}
```
This command produces no output.
Instead of using command line arguments, you can provide the tag keys in a JSON file, as shown in the following example.

```
aws cloudfront untag-resource \
    --resource {{arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE}} \
    --tag-keys {{file://tag-keys.json}}
```
Contents of tag-keys.json:

```
{
    "Items": [
        "Name",
        "Project"
    ]
}
```
When successful, this command has no output.
For more information, see [Tag a CloudFront resource](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/tagging.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/untag-resource.html) in *AWS CLI Command Reference*.
