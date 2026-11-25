---
title: "AWS IoT examples using AWS CLI: get-v2-logging-options"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: get-v2-logging-options."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-43.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-45.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: get-v2-logging-options.

## get-v2-logging-options

<a name="iot_GetV2LoggingOptions_cli_topic"></a>

The following code example shows how to use get-v2-logging-options.

AWS CLI
To list the current logging options
The following get-v2-logging-options example lists the current logging options for AWS IoT.

```
aws iot get-v2-logging-options
```
Output:

```
{
    "roleArn": "arn:aws:iam::123456789012:role/service-role/iotLoggingRole",
    "defaultLogLevel": "WARN",
    "disableAllLogs": false
}
```
For more information, see [Configure AWS IoT logging](https://docs.aws.amazon.com/iot/latest/developerguide/configure-logging.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [GetV2LoggingOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/get-v2-logging-options.html) in *AWS CLI Command Reference*.

## list-active-violations

<a name="iot_ListActiveViolations_cli_topic"></a>

The following code example shows how to use list-active-violations.

AWS CLI
To list the active violations
The following list-active-violations example lists all violations for the specified security profile.

```
aws iot list-active-violations \
    --security-profile-name {{Testprofile}}
```
Output:
