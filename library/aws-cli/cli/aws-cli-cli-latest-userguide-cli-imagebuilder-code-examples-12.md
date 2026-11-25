---
title: "Image Builder examples using AWS CLI: list-distribution-configurations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Image Builder examples using AWS CLI: list-distribution-configurations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-13.md
---

# Image Builder examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Image Builder examples using AWS CLI: list-distribution-configurations.

## list-distribution-configurations

<a name="imagebuilder_ListDistributionConfigurations_cli_topic"></a>

The following code example shows how to use list-distribution-configurations.

AWS CLI
To list distributions
The following list-distribution-configurations example lists all of your distributions.

```
aws imagebuilder list-distribution-configurations
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "distributionConfigurationSummaryList": [
        {
            "arn": "arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/myexampledistribution",
            "name": "MyExampleDistribution",
            "description": "Copies AMI to eu-west-1 and exports to S3",
            "dateCreated": "2020-02-19T18:40:10.529Z",
            "tags": {
                "KeyName": "KeyValue"
            }
        }
    ]
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [ListDistributionConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/list-distribution-configurations.html) in *AWS CLI Command Reference*.

## list-image-build-versions

<a name="imagebuilder_ListImageBuildVersions_cli_topic"></a>

The following code example shows how to use list-image-build-versions.

AWS CLI
To list image build versions
The following list-image-build-versions example lists all of the image build versions with a semantic version.

```
aws imagebuilder list-image-build-versions \
    --image-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:image/mybasicrecipe/2019.12.03}}
```
Output:
