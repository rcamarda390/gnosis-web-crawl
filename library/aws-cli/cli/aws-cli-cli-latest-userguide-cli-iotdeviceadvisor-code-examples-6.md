---
title: "Device Advisor examples using AWS CLI: start-suite-run"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotdeviceadvisor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Device Advisor examples using AWS CLI: start-suite-run."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotdeviceadvisor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotdeviceadvisor-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotdeviceadvisor-code-examples-7.md
---

# Device Advisor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotdeviceadvisor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device Advisor examples using AWS CLI: start-suite-run.

## start-suite-run

<a name="iotdeviceadvisor_StartSuiteRun_cli_topic"></a>

The following code example shows how to use start-suite-run.

AWS CLI
To start an IoT Device Advisor test suite run
The following start-suite-run example lists the available widgets in your AWS account.

```
aws iotdeviceadvisor start-suite-run \
    --suite-definition-id {{qqcsmtyyjabl}} \
    --suite-definition-version {{v1}} \
    --suite-run-configuration '{{{"primaryDevice":{"thingArn": "arn:aws:iot:us-west-2:123456789012:thing/MyIotThing","certificateArn":"arn:aws:iot:us-west-2:123456789012:cert/certFile"}}}}'
```
Output:

```
{
    "suiteRunId": "pwmucgw7lt9s",
    "suiteRunArn": "arn:aws:iotdeviceadvisor:us-west-2:123456789012:suiterun/qqcsmtyyjabl/pwmucgw7lk9s",
    "createdAt": "2022-12-02T15:43:05.581000-05:00"
}
```
For more information, see [Start a test suite run](https://docs.aws.amazon.com/iot/latest/developerguide/device-advisor-workflow.html#device-advisor-workflow-start-suite-run) in the *AWS IoT Core Developer Guide*.
+  For API details, see [StartSuiteRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotdeviceadvisor/start-suite-run.html) in *AWS CLI Command Reference*.

## stop-suite-run

<a name="iotdeviceadvisor_StopSuiteRun_cli_topic"></a>

The following code example shows how to use stop-suite-run.

AWS CLI
To stop an IoT Device Advisor test suite that is currently running
The following stop-suite-run example stops a device advisor test suite that is currently running with the specified suite definition ID and suite run ID.

```
aws iotdeviceadvisor stop-suite-run \
    --suite-definition-id {{qqcsmtyyjabl}} \
    --suite-run-id {{nzlfyhaa18oa}}
```
This command produces no output.
For more information, see [Stop a test suite run](https://docs.aws.amazon.com/iot/latest/developerguide/device-advisor-workflow.html#device-advisor-workflow-stop-suite-run) in the *AWS IoT Core Developer Guide*.
+  For API details, see [StopSuiteRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotdeviceadvisor/stop-suite-run.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="iotdeviceadvisor_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add to and modify the existing tags of an IoT Device Advisor resource
The following tag-resource example adds to and modifies the existing tags of a device advisor resource with the specified resource arn and tags. The device advisor resource can be a Suitedefinition-Arn or a Suiterun-Arn.

```
aws iotdeviceadvisor tag-resource \
    --resource-arn {{arn:aws:iotdeviceadvisor:us-west-2:123456789012:suitedefinition/ba0uyjpg38ny}} \
    --tags '{{{"TagKey": "TagValue"}}}'
```
This command produces no output.
For more information, see [Resource types defined by AWS IoT Core Device Advisor](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotdeviceadvisor.html#list_iotdeviceadvisor-resources-for-iam-policies) in the *Service Authorization Reference* and [Tagging your AWS IoT resources](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotdeviceadvisor/tag-resource.html) in *AWS CLI Command Reference*.
