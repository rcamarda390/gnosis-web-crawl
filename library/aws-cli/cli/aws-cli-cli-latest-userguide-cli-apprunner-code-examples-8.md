---
title: "App Runner examples using AWS CLI: describe-auto-scaling-configuration (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apprunner_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Runner examples using AWS CLI: describe-auto-scaling-configuration (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples-9.md
---

# App Runner examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apprunner_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Runner examples using AWS CLI: describe-auto-scaling-configuration (cont. 1).

## describe-auto-scaling-configuration (cont. 1)

```
{
    "AutoScalingConfiguration": {
        "AutoScalingConfigurationArn": "arn:aws:apprunner:us-west-2:123456789012:autoscalingconfiguration/high-availability/2/e76562f50d78042e819fead0f59672e6",
        "AutoScalingConfigurationName": "high-availability",
        "AutoScalingConfigurationRevision": 2,
        "CreatedAt": "2021-02-25T17:42:59Z",
        "Latest": true,
        "Status": "ACTIVE",
        "MaxConcurrency": 30,
        "MaxSize": 90,
        "MinSize": 5
    }
}
```
For more information, see [Managing App Runner automatic scaling](https://docs.aws.amazon.com/apprunner/latest/dg/manage-autoscaling.html) in the *AWS App Runner Developer Guide*.
Example 2: To describe a specific revision of an auto scaling configuration
The following describe-auto-scaling-configuration example get a description of a specific revision of an App Runner auto scaling configuration. To describe a specific revision, specify an ARN that includes the revision number.
In the example, several revisions exist and revision 1 is queried. The resulting object shows "Latest": false.

```
aws apprunner describe-auto-scaling-configuration \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "AutoScalingConfigurationArn": "arn:aws:apprunner:us-west-2:123456789012:autoscalingconfiguration/high-availability/1"
}
```
Output:

## describe-auto-scaling-configuration (cont. 2)

```
{
    "AutoScalingConfiguration": {
        "AutoScalingConfigurationArn": "arn:aws:apprunner:us-west-2:123456789012:autoscalingconfiguration/high-availability/1/2f50e7656d7819fead0f59672e68042e",
        "AutoScalingConfigurationName": "high-availability",
        "AutoScalingConfigurationRevision": 1,
        "CreatedAt": "2020-11-03T00:29:17Z",
        "Latest": false,
        "Status": "ACTIVE",
        "MaxConcurrency": 100,
        "MaxSize": 50,
        "MinSize": 5
    }
}
```
For more information, see [Managing App Runner automatic scaling](https://docs.aws.amazon.com/apprunner/latest/dg/manage-autoscaling.html) in the *AWS App Runner Developer Guide*.
+  For API details, see [DescribeAutoScalingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apprunner/describe-auto-scaling-configuration.html) in *AWS CLI Command Reference*.

## describe-custom-domains

<a name="apprunner_DescribeCustomDomains_cli_topic"></a>

The following code example shows how to use describe-custom-domains.

AWS CLI
To get descriptions of custom domain names associated with a service
The following describe-custom-domains example get descriptions and status of the custom domain names associated with an App Runner service.

```
aws apprunner describe-custom-domains \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "ServiceArn": "arn:aws:apprunner:us-west-2:123456789012:service/python-app/8fe1e10304f84fd2b0df550fe98a71fa"
}
```
Output:
