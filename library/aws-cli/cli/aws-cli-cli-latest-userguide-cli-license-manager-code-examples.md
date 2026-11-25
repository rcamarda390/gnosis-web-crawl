---
title: "License Manager examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use License Manager examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-license-manager-code-examples-2.md
---

# License Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_license-manager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use License Manager examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with License Manager.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-license-configuration

<a name="license-manager_CreateLicenseConfiguration_cli_topic"></a>

The following code example shows how to use create-license-configuration.

AWS CLI
Example 1: To create a license configuration
The following create-license-configuration example creates a license configuration with a hard limit of 10 cores.

```
aws license-manager create-license-configuration \
    --name {{my-license-configuration}} \
    --license-counting-type {{Core}} \
    --license-count {{10}} \
    --license-count-hard-limit
```
Output:

```
{
    "LicenseConfigurationArn": "arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba41EXAMPLE1111"
}
```
For more information, see [Create a self-managed license in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/create-license-configuration.html) in the *AWS License Manager User Guide*.
Example 2: To create a license configuration
The following create-license-configuration example creates a license configuration with a soft limit of 100 vCPUs. It uses a rule to enable vCPU optimization.

```
aws license-manager create-license-configuration \
    --name {{my-license-configuration}} \
    --license-counting-type {{vCPU}} \
    --license-count {{100}} \
    --license-rules {{"#honorVcpuOptimization=true"}}
```
Output:

```
{
    "LicenseConfigurationArn": "arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba41EXAMPLE2222"
}
```
For more information, see [Create a self-managed license in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/create-license-configuration.html) in the *AWS License Manager User Guide*.
+  For API details, see [CreateLicenseConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/create-license-configuration.html) in *AWS CLI Command Reference*.

## delete-license-configuration

<a name="license-manager_DeleteLicenseConfiguration_cli_topic"></a>

The following code example shows how to use delete-license-configuration.

AWS CLI
To delete a license configuration
The following delete-license-configuration example deletes the specified license configuration.

```
aws license-manager delete-license-configuration \
    --license-configuration-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-6eb6586f508a786a2ba4f56c1EXAMPLE}}
```
This command produces no output.
For more information, see [Delete a self-managed license in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/delete-license-configuration.html) in the *AWS License Manager User Guide*.
+  For API details, see [DeleteLicenseConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/license-manager/delete-license-configuration.html) in *AWS CLI Command Reference*.

## get-license-configuration

<a name="license-manager_GetLicenseConfiguration_cli_topic"></a>

The following code example shows how to use get-license-configuration.

AWS CLI
To get license configuration information
The following get-license-configuration example displays details for the specified license configuration.

```
aws license-manager get-license-configuration \
    --license-configuration-arn {{arn:aws:license-manager:us-west-2:123456789012:license-configuration:lic-38b658717b87478aaa7c00883EXAMPLE}}
```
Output:
