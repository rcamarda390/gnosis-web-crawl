---
title: "AWS IoT SiteWise examples using AWS CLI: create-portal"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: create-portal."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-6.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: create-portal.

## create-portal

<a name="iotsitewise_CreatePortal_cli_topic"></a>

The following code example shows how to use create-portal.

AWS CLI
To create a portal
The following create-portal example creates a web portal for a wind farm company. You can create portals only in the same Region where you enabled AWS Single Sign-On.

```
aws iotsitewise create-portal \
    --portal-name {{WindFarmPortal}} \
    --portal-description {{"A portal that contains wind farm projects for Example Corp."}} \
    --portal-contact-email {{support@example.com}} \
    --role-arn {{arn:aws:iam::123456789012:role/service-role/MySiteWiseMonitorServiceRole}}
```
Output:

```
{
    "portalId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "portalArn": "arn:aws:iotsitewise:us-west-2:123456789012:portal/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "portalStartUrl": "https://a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.app.iotsitewise.aws",
    "portalStatus": {
        "state": "CREATING"
    },
    "ssoApplicationId": "ins-a1b2c3d4-EXAMPLE"
}
```
For more information, see [Getting started with AWS IoT SiteWise Monitor](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/monitor-getting-started.html) in the *AWS IoT SiteWise User Guide* and [Enabling AWS SSO](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/monitor-getting-started.html) in the *AWS IoT SiteWise User Guide*..
+  For API details, see [CreatePortal](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/create-portal.html) in *AWS CLI Command Reference*.

## create-project

<a name="iotsitewise_CreateProject_cli_topic"></a>

The following code example shows how to use create-project.

AWS CLI
To create a project
The following create-project example creates a wind farm project.

```
aws iotsitewise create-project \
    --portal-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --project-name {{"Wind Farm 1"}} \
    --project-description {{"Contains asset visualizations for Wind Farm #1 for Example Corp."}}
```
Output:

```
{
    "projectId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "projectArn": "arn:aws:iotsitewise:us-west-2:123456789012:project/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Creating projects](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/create-projects.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [CreateProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/create-project.html) in *AWS CLI Command Reference*.

## delete-access-policy

<a name="iotsitewise_DeleteAccessPolicy_cli_topic"></a>

The following code example shows how to use delete-access-policy.

AWS CLI
To revoke a user's access to a project or portal
The following delete-access-policy example deletes an access policy that grants a user administrative access to a portal.

```
aws iotsitewise delete-access-policy \
    --access-policy-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Adding or removing portal administrators](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/portal-change-admins.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DeleteAccessPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/delete-access-policy.html) in *AWS CLI Command Reference*.

## delete-asset-model

<a name="iotsitewise_DeleteAssetModel_cli_topic"></a>

The following code example shows how to use delete-asset-model.

AWS CLI
To delete an asset model
The following delete-asset-model example deletes a wind turbine asset model.

```
aws iotsitewise delete-asset-model \
    --asset-model-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "assetModelStatus": {
        "state": "DELETING"
    }
}
```
For more information, see [Deleting asset models](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/delete-asset-models.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DeleteAssetModel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/delete-asset-model.html) in *AWS CLI Command Reference*.
