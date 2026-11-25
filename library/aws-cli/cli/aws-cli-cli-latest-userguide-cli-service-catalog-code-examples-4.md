---
title: "Service Catalog examples using AWS CLI: create-provisioned-product-plan"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: create-provisioned-product-plan."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-5.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: create-provisioned-product-plan.

## create-provisioned-product-plan

<a name="service-catalog_CreateProvisionedProductPlan_cli_topic"></a>

The following code example shows how to use create-provisioned-product-plan.

AWS CLI
To create a plan
The following create-provisioned-product-plan example creates a plan.

```
aws servicecatalog create-provisioned-product-plan \
    --plan-name {{test-plan}} \
    --plan-type {{CLOUDFORMATION}} \
    --product-id {{prod-cfrfxmraxxxxx}} \
    --provisioned-product-name {{test-pp}} \
    --provisioning-artifact-id {{pa-7wz4cu5cxxxxx}}
```
Output:

```
{
    "PlanName": "test-plan",
    "PlanId": "plan-cuxae3z6gxxxx",
    "ProvisionProductId": "pp-7kh7wbc4xxxxx",
    "ProvisionedProductName": "test-pp",
    "ProvisioningArtifactId": "pa-7wz4cu5cxxxxx"
}
```
For more information, see [Creating a launch plan](https://docs.aws.amazon.com/servicecatalog/latest/userguide/launch-plan.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [CreateProvisionedProductPlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/create-provisioned-product-plan.html) in *AWS CLI Command Reference*.

## create-provisioning-artifact

<a name="service-catalog_CreateProvisioningArtifact_cli_topic"></a>

The following code example shows how to use create-provisioning-artifact.

AWS CLI
To create a provisioning artifact
The following create-provisioning-artifact example creates a provisioning artifact, using a JSON file to pass parameters.

```
aws servicecatalog create-provisioning-artifact \
    --cli-input-json {{file://create-provisioning-artifact-input.json}}
```
Contents of create-provisioning-artifact-input.json:

```
{
    "ProductId": "prod-nfi2abcdefghi",
    "Parameters": {
        "Name": "test-provisioning-artifact",
        "Description": "test description",
        "Info": {
            "LoadTemplateFromURL": "https://s3-us-west-1.amazonaws.com/cloudformation-templates-us-west-1/my-cfn-template.template"
        },
        "Type": "CLOUD_FORMATION_TEMPLATE"
    }
}
```
Output:

```
{
    "Info": {
        "TemplateUrl": "https://s3-us-west-1.amazonaws.com/cloudformation-templates-us-west-1/my-cfn-template.template"
    },
    "Status": "CREATING",
    "ProvisioningArtifactDetail": {
        "Id": "pa-bb4abcdefwnaio",
        "Name": "test-provisioning-artifact",
        "Description": "test description",
        "Active": true,
        "Type": "CLOUD_FORMATION_TEMPLATE",
        "CreatedTime": 1576022545.0
    }
}
```
For more information, see [Managing Versions](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/managing-versions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [CreateProvisioningArtifact](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/create-provisioning-artifact.html) in *AWS CLI Command Reference*.

## create-tag-option

<a name="service-catalog_CreateTagOption_cli_topic"></a>

The following code example shows how to use create-tag-option.

AWS CLI
To create a TagOption
The following create-tag-option example creates a TagOption.

```
aws servicecatalog create-tag-option \
    --key {{1234}} \
    --value {{name}}
```
Output:

```
{
    "TagOptionDetail": {
    "Id": "tag-iabcdn4fzjjms",
    "Value": "name",
    "Active": true,
    "Key": "1234"
    }
}
```
For more information, see [AWS Service Catalog TagOption Library](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/tagoptions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [CreateTagOption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/create-tag-option.html) in *AWS CLI Command Reference*.
