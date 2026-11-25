---
title: "Service Catalog examples using AWS CLI: describe-provisioning-artifact"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: describe-provisioning-artifact."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-11.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: describe-provisioning-artifact.

## describe-provisioning-artifact

<a name="service-catalog_DescribeProvisioningArtifact_cli_topic"></a>

The following code example shows how to use describe-provisioning-artifact.

AWS CLI
To describe a provisioning artifact
The following describe-provisioning-artifact example displays details for the specified provisioning artifact.

```
aws servicecatalog describe-provisioning-artifact \
    --provisioning-artifact-id {{pa-pcz347abcdcfm}} \
    --product-id {{prod-abcdfz3syn2rg}}
```
Output:

```
{
    "Info": {
        "TemplateUrl": "https://awsdocs.s3.amazonaws.com/servicecatalog/myexampledevelopment-environment.template"
    },
    "ProvisioningArtifactDetail": {
        "Id": "pa-pcz347abcdcfm",
        "Active": true,
        "Type": "CLOUD_FORMATION_TEMPLATE",
        "Description": "updated description",
        "CreatedTime": 1562097906.0,
        "Name": "updated name"
    },
    "Status": "AVAILABLE"
}
```
For more information, see [Managing Versions](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/managing-versions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DescribeProvisioningArtifact](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-provisioning-artifact.html) in *AWS CLI Command Reference*.

## describe-provisioning-parameters

<a name="service-catalog_DescribeProvisioningParameters_cli_topic"></a>

The following code example shows how to use describe-provisioning-parameters.

AWS CLI
To describe provisioning parameters
The following describe-provisioning-parameters example describes provisioning parameters.

```
aws servicecatalog describe-provisioning-parameters \
    --product-id {{prod-cfrfxmraxxxxx}} \
    --provisioning-artifact-id {{pa-7wz4cu5cxxxxx}} \
    --path-id {{lpv3-y3fnkeslpxxxx}}
```
Output:

## describe-provisioning-parameters (cont. 1)

```
{
    "ProvisioningArtifactParameters": [
        {
            "ParameterKey": "Size",
            "ParameterType": "String",
            "IsNoEcho": false,
            "ParameterConstraints": {
                "AllowedValues": []
            }
        }
    ],
    "ConstraintSummaries": [
        {
            "Type": "LAUNCH"
        }
    ],
    "UsageInstructions": [
        {
            "Type": "rules",
            "Value": "{}"
        },
        {
            "Type": "version",
            "Value": "2010-09-09"
        },
        {
            "Type": "launchAsRole",
            "Value": "arn:aws:iam::123456789012:role/NewLaunchRole"
        },
        {
            "Type": "tagUpdateOnProvisionedProduct",
            "Value": "NOT_ALLOWED"
        }
    ],
    "TagOptions": [
        {
            "Key": "Application Name",
            "Values": [
                "Testing Tag",
                "Testing Tag Options"
            ]
        }
    ],
    "ProvisioningArtifactPreferences": {},
    "ProvisioningArtifactOutputs": [
        {
            "Key": "pa-7wz4cu5cxxxxx",
            "Description": ""
        }
    ],
    "ProvisioningArtifactOutputKeys": []
}
```
For more information, see [Launching a product](https://docs.aws.amazon.com/servicecatalog/latest/userguide/enduser-launch.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [DescribeProvisioningParameters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-provisioning-parameters.html) in *AWS CLI Command Reference*.
