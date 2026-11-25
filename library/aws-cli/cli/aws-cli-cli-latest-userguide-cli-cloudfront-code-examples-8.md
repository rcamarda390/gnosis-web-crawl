---
title: "CloudFront examples using AWS CLI: create-distribution-with-tags (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: create-distribution-with-tags (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-9.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: create-distribution-with-tags (cont. 4).

## create-distribution-with-tags (cont. 4)

For more information, see [Tag a CloudFront resource](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/tagging.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [CreateDistributionWithTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/create-distribution-with-tags.html) in *AWS CLI Command Reference*.

## create-distribution

<a name="cloudfront_CreateDistribution_cli_topic"></a>

The following code example shows how to use create-distribution.

AWS CLI
Example 1: To create a CloudFront distribution
The following create-distribution example creates a distribution for an S3 bucket named amzn-s3-demo-bucket, and also specifies index.html as the default root object, using command line arguments.

```
aws cloudfront create-distribution \
    --origin-domain-name {{amzn-s3-demo-bucket.s3.amazonaws.com}} \
    --default-root-object {{index.html}}
```
Output:
