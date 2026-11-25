---
title: "AWS IoT SiteWise examples using AWS CLI: list-portals"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: list-portals."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-16.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: list-portals.

## list-portals

<a name="iotsitewise_ListPortals_cli_topic"></a>

The following code example shows how to use list-portals.

AWS CLI
To list all portals
The following list-portals example lists all portals that are defined in your AWS account in the current Region.

```
aws iotsitewise list-portals
```
Output:

```
{
    "portalSummaries": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "name": "WindFarmPortal",
            "description": "A portal that contains wind farm projects for Example Corp.",
            "startUrl": "https://a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.app.iotsitewise.aws",
            "creationDate": "2020-02-04T23:01:52.90248068Z",
            "lastUpdateDate": "2020-02-04T23:01:52.90248078Z",
            "roleArn": "arn:aws:iam::123456789012:role/service-role/MySiteWiseMonitorServiceRole"
        }
    ]
}
```
For more information, see [Administering your portals](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/administer-portals.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [ListPortals](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/list-portals.html) in *AWS CLI Command Reference*.

## list-project-assets

<a name="iotsitewise_ListProjectAssets_cli_topic"></a>

The following code example shows how to use list-project-assets.

AWS CLI
To list all assets associated to a project
The following list-project-assets example lists all assets that are associated to a wind farm project.

```
aws iotsitewise list-project-assets \
    --project-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "assetIds": [
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
    ]
}
```
For more information, see [Adding assets to projects](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/add-assets-to-projects-sd.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [ListProjectAssets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/list-project-assets.html) in *AWS CLI Command Reference*.

## list-projects

<a name="iotsitewise_ListProjects_cli_topic"></a>

The following code example shows how to use list-projects.

AWS CLI
To list all projects in a portal
The following list-projects example lists all projects that are defined in a portal.

```
aws iotsitewise list-projects \
    --portal-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "projectSummaries": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "name": "Wind Farm 1",
            "description": "Contains asset visualizations for Wind Farm #1 for Example Corp.",
            "creationDate": "2020-02-20T21:58:43.362246001Z",
            "lastUpdateDate": "2020-02-20T21:58:43.362246095Z"
        }
    ]
}
```
For more information, see [Viewing project details](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/view-project-details.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [ListProjects](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/list-projects.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="iotsitewise_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list all tags for a resource
The following list-tags-for-resource example lists all tags for a wind turbine asset.

```
aws iotsitewise list-tags-for-resource \
    --resource-arn {{arn:aws:iotsitewise:us-west-2:123456789012:asset/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "tags": {
        "Owner": "richard-roe"
    }
}
```
For more information, see [Tagging your resources](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/tag-resources.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/list-tags-for-resource.html) in *AWS CLI Command Reference*.
