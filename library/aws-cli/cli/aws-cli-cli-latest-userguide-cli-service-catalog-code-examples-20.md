---
title: "Service Catalog examples using AWS CLI: update-provisioning-artifact"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: update-provisioning-artifact."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-19.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: update-provisioning-artifact.

## update-provisioning-artifact

<a name="service-catalog_UpdateProvisioningArtifact_cli_topic"></a>

The following code example shows how to use update-provisioning-artifact.

AWS CLI
To update a provisioning artifact
The following update-provisioning-artifact example updates the name and description of the specified provisioning artifact, using a JSON file to pass parameters.

```
aws servicecatalog update-provisioning-artifact \
    --cli-input-json {{file://update-provisioning-artifact-input.json}}
```
Contents of update-provisioning-artifact-input.json:

```
{
    "ProductId": "prod-abcdfz3syn2rg",
    "ProvisioningArtifactId": "pa-pcz347abcdcfm",
    "Name": "updated name",
    "Description": "updated description"
}
```
Output:

```
{
    "Info": {
        "TemplateUrl": "https://awsdocs.s3.amazonaws.com/servicecatalog/myexampledevelopment-environment.template"
    },
    "Status": "AVAILABLE",
    "ProvisioningArtifactDetail": {
        "Active": true,
        "Description": "updated description",
        "Id": "pa-pcz347abcdcfm",
        "Name": "updated name",
        "Type": "CLOUD_FORMATION_TEMPLATE",
        "CreatedTime": 1562097906.0
    }
}
```
For more information, see [Managing Versions](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/managing-versions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [UpdateProvisioningArtifact](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/update-provisioning-artifact.html) in *AWS CLI Command Reference*.

## update-tag-option

<a name="service-catalog_UpdateTagOption_cli_topic"></a>

The following code example shows how to use update-tag-option.

AWS CLI
To update a TagOption
The following update-tag-option example updates the value of a TagOption, using the specified JSON file.

```
aws servicecatalog update-tag-option \
    --cli-input-json {{file://update-tag-option-input.json}}
```
Contents of update-tag-option-input.json:

```
{
    "Id": "tag-iabcdn4fzjjms",
    "Value": "newvalue",
    "Active": true
}
```
Output:

```
{
    "TagOptionDetail": {
        "Value": "newvalue",
        "Key": "1234",
        "Active": true,
        "Id": "tag-iabcdn4fzjjms"
    }
}
```
For more information, see [AWS Service Catalog TagOption Library](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/tagoptions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [UpdateTagOption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/update-tag-option.html) in *AWS CLI Command Reference*.
