---
title: "Image Builder examples using AWS CLI: get-component-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Image Builder examples using AWS CLI: get-component-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-imagebuilder-code-examples-7.md
---

# Image Builder examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_imagebuilder_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Image Builder examples using AWS CLI: get-component-policy.

## get-component-policy

<a name="imagebuilder_GetComponentPolicy_cli_topic"></a>

The following code example shows how to use get-component-policy.

AWS CLI
To get component policy details
The following get-component-policy example lists the details of a component policy by specifying its ARN.

```
aws imagebuilder get-component-policy \
    --component-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/2019.12.03/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "policy": "{ \"Version\": \"2012-10-17\", \"Statement\": [ { \"Effect\": \"Allow\", \"Principal\": { \"AWS\": [ \"123456789012\" ] }, \"Action\": [ \"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\" ], \"Resource\": [ \"arn:aws:imagebuilder:us-west-2:123456789012:component/my-example-component/2019.12.03/1\" ] } ] }"
}
```
For more information, see [Share Image Builder resources with AWS RAM](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-shared-resources.html) in the *EC2 Image Builder User Guide*.
+  For API details, see [GetComponentPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-component-policy.html) in *AWS CLI Command Reference*.

## get-component

<a name="imagebuilder_GetComponent_cli_topic"></a>

The following code example shows how to use get-component.

AWS CLI
To get component details
The following get-component example lists the details of a component by specifying its ARN.

```
aws imagebuilder get-component \
    --component-build-version-arn {{arn:aws:imagebuilder:us-west-2:123456789012:component/component-name/1.0.0/1}}
```
Output:

```
{
    "requestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "component": {
        "arn": "arn:aws:imagebuilder:us-west-2:123456789012:component/component-name/1.0.0/1",
        "name": "component-name",
        "version": "1.0.0",
        "type": "TEST",
        "platform": "Linux",
        "owner": "123456789012",
        "data": "name: HelloWorldTestingDocument\ndescription: This is hello world testing document.\nschemaVersion: 1.0\n\nphases:\n  - name: test\n    steps:\n      - name: HelloWorldStep\n        action: ExecuteBash\n        inputs:\n          commands:\n            - echo \"Hello World! Test.\"\n",
        "encrypted": true,
        "dateCreated": "2020-01-27T20:43:30.306Z",
        "tags": {}
    }
}
```
For more information, see [Manage custom image creation in Image Builder through a repeatable pipeline process](https://docs.aws.amazon.com/imagebuilder/latest/userguide/manage-pipelines.html) in the *EC2 Image Builder Users Guide*.
+  For API details, see [GetComponent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/imagebuilder/get-component.html) in *AWS CLI Command Reference*.

## get-distribution-configuration

<a name="imagebuilder_GetDistributionConfiguration_cli_topic"></a>

The following code example shows how to use get-distribution-configuration.

AWS CLI
To get the details of a distribution configuration
The following get-distribution-configuration example displays the details of a distribution configuration by specifying its ARN.

```
aws imagebuilder get-distribution-configuration \
    --distribution-configuration-arn {{arn:aws:imagebuilder:us-west-2:123456789012:distribution-configuration/myexampledistribution}}
```
Output:
