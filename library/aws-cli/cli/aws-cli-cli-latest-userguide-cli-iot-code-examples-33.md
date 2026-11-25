---
title: "AWS IoT examples using AWS CLI: describe-provisioning-template-version"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: describe-provisioning-template-version."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-34.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: describe-provisioning-template-version.

## describe-provisioning-template-version

<a name="iot_DescribeProvisioningTemplateVersion_cli_topic"></a>

The following code example shows how to use describe-provisioning-template-version.

AWS CLI
To describe a provisioning template version
The following describe-provisioning-template-version example describes a provisioning template version.

```
aws iot describe-provisioning-template-version \
    --template-name {{MyTestProvisioningTemplate}} \
    --version-id {{1}}
```
Output:

```
{
    "versionId": 1,
    "creationDate": 1589308310.574,
    "templateBody": "{\"Parameters\":{\"SerialNumber\":{\"Type\":\"String\"},\"AWS::IoT::Certificate::Id\":{\"Type\":\"String\"}},\"Resources\":{\"certificate\":{\"Properties\":{\"CertificateId\":{\"Ref\":\"AWS::IoT::Certificate::Id\"},\"Status\":\"Active\"},\"Type\":\"AWS::IoT::Certificate\"},\"policy\":{\"Properties\":{\"PolicyName\":\"MyIotPolicy\"},\"Type\":\"AWS::IoT::Policy\"},\"thing\":{\"OverrideSettings\":{\"AttributePayload\":\"MERGE\",\"ThingGroups\":\"DO_NOTHING\",\"ThingTypeName\":\"REPLACE\"},\"Properties\":{\"AttributePayload\":{},\"ThingGroups\":[],\"ThingName\":{\"Fn::Join\":[\"\",[\"DemoGroup_\",{\"Ref\":\"SerialNumber\"}]]},\"ThingTypeName\":\"VirtualThings\"},\"Type\":\"AWS::IoT::Thing\"}}}",
    "isDefaultVersion": true
}
```
For more information, see [Provisioning devices that don't have device certificates using fleet provisioning](https://docs.aws.amazon.com/iot/latest/developerguide/provision-wo-cert.html) in the *AWS IoT Core Developers Guide*.
+  For API details, see [DescribeProvisioningTemplateVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/describe-provisioning-template-version.html) in *AWS CLI Command Reference*.

## describe-provisioning-template

<a name="iot_DescribeProvisioningTemplate_cli_topic"></a>

The following code example shows how to use describe-provisioning-template.

AWS CLI
To describe a provisioning template
The following describe-provisioning-template example describes a provisioning template.

```
aws iot describe-provisioning-template \
    --template-name {{MyTestProvisioningTemplate}}
```
Output:

```
{
    "templateArn": "arn:aws:iot:us-west-2:57EXAMPLE833:provisioningtemplate/MyTestProvisioningTemplate",
    "templateName": "MyTestProvisioningTemplate",
    "creationDate": 1589308310.574,
    "lastModifiedDate": 1589308345.539,
    "defaultVersionId": 1,
    "templateBody": "{\"Parameters\":{\"SerialNumber\":{\"Type\":\"String\"},\"AWS::IoT::Certificate::Id\":{\"Type\":\"String\"}},\"Resources\":{\"certificate\":{\"Properties\":{\"CertificateId\":{\"Ref\":\"AWS::IoT::Certificate::Id\"},\"Status\":\"Active\"},\"Type\":\"AWS::IoT::Certificate\"},\"policy\":{\"Properties\":{\"PolicyName\":\"MyIotPolicy\"},\"Type\":\"AWS::IoT::Policy\"},\"thing\":{\"OverrideSettings\":{\"AttributePayload\":\"MERGE\",\"ThingGroups\":\"DO_NOTHING\",\"ThingTypeName\":\"REPLACE\"},\"Properties\":{\"AttributePayload\":{},\"ThingGroups\":[],\"ThingName\":{\"Fn::Join\":[\"\",[\"DemoGroup_\",{\"Ref\":\"SerialNumber\"}]]},\"ThingTypeName\":\"VirtualThings\"},\"Type\":\"AWS::IoT::Thing\"}}}",
    "enabled": true,
    "provisioningRoleArn": "arn:aws:iam::123456789012:role/service-role/IoT_access"
}
```
For more information, see [Provisioning devices that don't have device certificates using fleet provisioning](https://docs.aws.amazon.com/iot/latest/developerguide/provision-wo-cert.html) in the *AWS IoT Core Developers Guide*.
+  For API details, see [DescribeProvisioningTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/describe-provisioning-template.html) in *AWS CLI Command Reference*.
