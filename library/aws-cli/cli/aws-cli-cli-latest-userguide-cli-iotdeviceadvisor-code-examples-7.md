---
title: "Device Advisor examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotdeviceadvisor_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Device Advisor examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotdeviceadvisor-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotdeviceadvisor-code-examples-6.md
---

# Device Advisor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotdeviceadvisor_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device Advisor examples using AWS CLI: untag-resource.

## untag-resource

<a name="iotdeviceadvisor_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove the existing tags from an IoT Device Advisor resource
The following untag-resource example removes the existing tags from a device advisor resource with the specified resource arn and tag key. The device advisor resource can be a Suitedefinition-Arn or a Suiterun-Arn.

```
aws iotdeviceadvisor untag-resource \
    --resource-arn {{arn:aws:iotdeviceadvisor:us-west-2:123456789012:suitedefinition/ba0uyjpg38ny}} \
    --tag-keys {{"TagKey"}}
```
This command produces no output.
For more information, see [Resource types defined by AWS IoT Core Device Advisor](https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotdeviceadvisor.html#list_iotdeviceadvisor-resources-for-iam-policies) in the *Service Authorization Reference* and [Tagging your AWS IoT resources](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotdeviceadvisor/untag-resource.html) in *AWS CLI Command Reference*.

## update-suite-definition

<a name="iotdeviceadvisor_UpdateSuiteDefinition_cli_topic"></a>

The following code example shows how to use update-suite-definition.

AWS CLI
Example 1: To update an IoT Device Advisor test suite
The following update-suite-definition example updates a device advisor test suite in the AWS IoT with the specified suite definition ID and suite definition configuration.

```
aws iotdeviceadvisor update-suite-definition \
    --suite-definition-id {{3hsn88h4p2g5}} \
    --suite-definition-configuration '{{{
        "suiteDefinitionName": "TestSuiteName",
        "devices": [{"thingArn":"arn:aws:iot:us-west-2:123456789012:thing/MyIotThing"}],
        "intendedForQualification": false,
        "rootGroup": "{\"configuration\":{},\"tests\":[{\"name\":\"MQTT Connect\",\"configuration\":{\"EXECUTION_TIMEOUT\":120},\"tests\":[{\"name\":\"MQTT_Connect\",\"configuration\":{},\"test\":{\"id\":\"MQTT_Connect\",\"testCase\":null,\"version\":\"0.0.0\"}}]}]}",
        "devicePermissionRoleArn": "arn:aws:iam::123456789012:role/Myrole"}}}'
```
Output:

```
{
    "suiteDefinitionId": "3hsn88h4p2g5",
    "suiteDefinitionName": "TestSuiteName",
    "suiteDefinitionVersion": "v3",
    "createdAt": "2022-11-17T14:15:56.830000-05:00",
    "lastUpdatedAt": "2022-12-02T16:02:45.857000-05:00"
}
```
Example 2: To update an IoT Device Advisor Qualification test suite
The following update-suite-definition example updates a device advisor qualification test suite in the AWS IoT with the specified suite definition ID and suite definition configuration.

```
aws iotdeviceadvisor update-suite-definition \
    --suite-definition-id {{txgsuolk2myj}} \
    --suite-definition-configuration '{{{
        "suiteDefinitionName": "TestSuiteName",
        "devices": [{"thingArn":"arn:aws:iot:us-west-2:123456789012:thing/MyIotThing"}],
        "intendedForQualification": true,
        "rootGroup": "",
        "devicePermissionRoleArn": "arn:aws:iam::123456789012:role/Myrole"}}}'
```
Output:

## update-suite-definition (cont. 1)

```
{
    "suiteDefinitionId": "txgsuolk2myj",
    "suiteDefinitionName": "TestSuiteName",
    "suiteDefinitionVersion": "v3",
    "createdAt": "2022-11-17T14:15:56.830000-05:00",
    "lastUpdatedAt": "2022-12-02T16:02:45.857000-05:00"
}
```
For more information, see [Device Advisor workflow](https://docs.aws.amazon.com/iot/latest/developerguide/device-advisor-workflow.html#device-advisor-workflow-create-suite-definition) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UpdateSuiteDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotdeviceadvisor/update-suite-definition.html) in *AWS CLI Command Reference*.
