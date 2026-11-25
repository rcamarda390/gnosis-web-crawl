---
title: "AWS IoT examples using AWS CLI: update-indexing-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: update-indexing-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-73.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-75.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: update-indexing-configuration.

## update-indexing-configuration

<a name="iot_UpdateIndexingConfiguration_cli_topic"></a>

The following code example shows how to use update-indexing-configuration.

AWS CLI
To enable thing indexing
The following update-indexing-configuration example enables thing indexing to support searching registry data, shadow data, and thing connectivity status using the AWS\_Things index.

```
aws iot update-indexing-configuration \
    --thing-indexing-configuration {{thingIndexingMode=REGISTRY_AND_SHADOW,thingConnectivityIndexingMode=STATUS}}
```
This command produces no output.
For more information, see [Managing Thing Indexing](https://docs.aws.amazon.com/iot/latest/developerguide/managing-index.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdateIndexingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-indexing-configuration.html) in *AWS CLI Command Reference*.

## update-job

<a name="iot_UpdateJob_cli_topic"></a>

The following code example shows how to use update-job.

AWS CLI
To update a job
The following update-job example updates the description of the job whose ID is example-job-01.

```
aws iot update-job \
    --job-id {{"example-job-01"}} \
    --description {{"example job test"}}
```
This command produces no output.
For more information, see [Creating and Managing Jobs (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/manage-job-cli.html) in the *AWS IoT Developer Guide*.
+  For API details, see [UpdateJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-job.html) in *AWS CLI Command Reference*.

## update-mitigation-action

<a name="iot_UpdateMitigationAction_cli_topic"></a>

The following code example shows how to use update-mitigation-action.

AWS CLI
To update a mitigation action
The following update-mitigation-action example updates the specified mitigation action named AddThingsToQuarantineGroupAction, changes the thing group name, and sets overrideDynamicGroups to false. You can verify your changes by using the describe-mitigation-action command.

```
aws iot update-mitigation-action \
    --cli-input-json "{ \"actionName\": \"AddThingsToQuarantineGroupAction\", \"actionParams\": { \"addThingsToThingGroupParams\": {\"thingGroupNames\":[\"QuarantineGroup2\"],\"overrideDynamicGroups\": false}}}"
```
Output:

```
{
    "actionArn": "arn:aws:iot:us-west-2:123456789012:mitigationaction/AddThingsToQuarantineGroupAction",
    "actionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [UpdateMitigationAction (Mitigation Action Commands)](https://docs.aws.amazon.com/iot/latest/developerguide/mitigation-action-commands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [UpdateMitigationAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-mitigation-action.html) in *AWS CLI Command Reference*.

## update-provisioning-template

<a name="iot_UpdateProvisioningTemplate_cli_topic"></a>

The following code example shows how to use update-provisioning-template.

AWS CLI
To update a provisioning template
The following update-provisioning-template example modifies the description and role arn for the specified provisioning template and enables the template.

```
aws iot update-provisioning-template \
    --template-name {{widget-template}} \
    --enabled \
    --description {{"An updated provisioning template for widgets"}} \
    --provisioning-role-arn {{arn:aws:iam::123456789012:role/Provision_role}}
```
This command produces no output.
For more information, see [AWS IoT Secure Tunneling](https://docs.aws.amazon.com/iot/latest/developerguide/secure-tunneling.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UpdateProvisioningTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-provisioning-template.html) in *AWS CLI Command Reference*.
