---
title: "Image Builder examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Image Builder examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-19.md
---

# Image Builder examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Image Builder examples using AWS CLI: untag-resource.

## untag-resource

<a name="imagebuilder_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a resource
The following untag-resource example removes a tag from a resource using a JSON file.

```
aws imagebuilder untag-resource \
    --cli-input-json {{file://untag-resource.json}}
```
Contents of untag-resource.json:

```
{
    "resourceArn": "arn:aws:imagebuilder:us-west-2:123456789012:image-pipeline/mywindows2016pipeline",
    "tagKeys": [
        "KeyName"
    ]
}
```
This command produces no output.
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/untag-resource.html) in *AWS CLI Command Reference*.

## update-distribution-configuration

<a name="imagebuilder_UpdateDistributionConfiguration_cli_topic"></a>

The following code example shows how to use update-distribution-configuration.

AWS CLI
To update a distribution configuration
The following update-distribution-configuration example updates a distribution configuration using a JSON file.

```
aws imagebuilder update-distribution-configuration \
    --cli-input-json {{file://update-distribution-configuration.json}}
```
Contents of update-distribution-configuration.json:

```
{
    "distributionConfigurationArn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/myexampledistribution",
    "description": "Copies AMI to eu-west-2 and exports to S3",
    "distributions": [
        {
            "region": "us-west-2",
            "amiDistributionConfiguration": {
                "name": "Name {{imagebuilder:buildDate}}",
                "description": "An example image name with parameter references"
            }
        },
        {
            "region": "eu-west-2",
            "amiDistributionConfiguration": {
                "name": "My {{imagebuilder:buildVersion}} image {{imagebuilder:buildDate}}"
            }
        }
    ]
}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [UpdateDistributionConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/update-distribution-configuration.html) in *AWS CLI Command Reference*.
