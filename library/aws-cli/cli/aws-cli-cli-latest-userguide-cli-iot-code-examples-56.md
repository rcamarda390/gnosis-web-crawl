---
title: "AWS IoT examples using AWS CLI: list-provisioning-template-versions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: list-provisioning-template-versions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-55.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-57.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: list-provisioning-template-versions.

## list-provisioning-template-versions

<a name="iot_ListProvisioningTemplateVersions_cli_topic"></a>

The following code example shows how to use list-provisioning-template-versions.

AWS CLI
To list provisioning template versions
The following list-provisioning-template-versions example lists the available versions of the specified provisioning template.

```
aws iot list-provisioning-template-versions \
    --template-name {{"widget-template"}}
```
Output:

```
{
    "versions": [
        {
            "versionId": 1,
            "creationDate": 1574800471.339,
            "isDefaultVersion": true
        },
        {
            "versionId": 2,
            "creationDate": 1574801192.317,
            "isDefaultVersion": false
        }
    ]
}
```
For more information, see [AWS IoT Secure Tunneling](https://docs.aws.amazon.com/iot/latest/developerguide/secure-tunneling.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [ListProvisioningTemplateVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-provisioning-template-versions.html) in *AWS CLI Command Reference*.

## list-provisioning-templates

<a name="iot_ListProvisioningTemplates_cli_topic"></a>

The following code example shows how to use list-provisioning-templates.

AWS CLI
To list provisioning templates
The following list-provisioning-templates example lists all of the provisioning templates in your AWS account.

```
aws iot list-provisioning-templates
```
Output:

```
{
    "templates": [
        {
            "templateArn": "arn:aws:iot:us-west-2:123456789012:provisioningtemplate/widget-template",
            "templateName": "widget-template",
            "description": "A provisioning template for widgets",
            "creationDate": 1574800471.367,
            "lastModifiedDate": 1574801192.324,
            "enabled": false
        }
    ]
}
```
For more information, see [AWS IoT Secure Tunneling](https://docs.aws.amazon.com/iot/latest/developerguide/secure-tunneling.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [ListProvisioningTemplates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-provisioning-templates.html) in *AWS CLI Command Reference*.

## list-role-aliases

<a name="iot_ListRoleAliases_cli_topic"></a>

The following code example shows how to use list-role-aliases.

AWS CLI
To list the AWS IoT role aliases in your AWS account
The following list-role-aliases example lists the AWS IoT role aliases in your AWS account.

```
aws iot list-role-aliases
```
Output:

```
{
    "roleAliases": [
        "ResidentAlias",
        "ElectricianAlias"
    ]
}
```
For more information, see [Authorizing direct calls to AWS services using AWS IoT Core credential provider](https://docs.aws.amazon.com/iot/latest/developerguide/authorizing-direct-aws.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [ListRoleAliases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/list-role-aliases.html) in *AWS CLI Command Reference*.
