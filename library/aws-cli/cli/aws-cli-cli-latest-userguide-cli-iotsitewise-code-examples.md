---
title: "AWS IoT SiteWise examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-2.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS IoT SiteWise.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-assets

<a name="iotsitewise_AssociateAssets_cli_topic"></a>

The following code example shows how to use associate-assets.

AWS CLI
To associate a child asset to a parent asset
The following associate-assets example associates a wind turbine asset to a wind farm asset, where the wind turbine asset model exists as a hierarchy in the wind farm asset model.

```
aws iotsitewise associate-assets \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --hierarchy-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --child-asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
This command produces no output.
For more information, see [Associating assets](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/add-associated-assets.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [AssociateAssets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/associate-assets.html) in *AWS CLI Command Reference*.

## batch-associate-project-assets

<a name="iotsitewise_BatchAssociateProjectAssets_cli_topic"></a>

The following code example shows how to use batch-associate-project-assets.

AWS CLI
To associate an asset to a project
The following batch-associate-project-assets example associates a wind farm asset to a project.

```
aws iotsitewise batch-associate-project-assets \
    --project-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --asset-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Adding assets to projects](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/add-assets-to-projects-sd.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [BatchAssociateProjectAssets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/batch-associate-project-assets.html) in *AWS CLI Command Reference*.

## batch-disassociate-project-assets

<a name="iotsitewise_BatchDisassociateProjectAssets_cli_topic"></a>

The following code example shows how to use batch-disassociate-project-assets.

AWS CLI
To disassociate an asset from a project
The following batch-disassociate-project-assets example disassociates a wind farm asset from a project.

```
aws iotsitewise batch-disassociate-project-assets \
    --project-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --asset-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Adding assets to projects](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/add-assets-to-projects-sd.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [BatchDisassociateProjectAssets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/batch-disassociate-project-assets.html) in *AWS CLI Command Reference*.
