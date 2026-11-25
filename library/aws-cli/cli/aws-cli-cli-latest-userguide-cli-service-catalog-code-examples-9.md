---
title: "Service Catalog examples using AWS CLI: describe-provisioned-product-plan"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: describe-provisioned-product-plan."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-10.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: describe-provisioned-product-plan.

## describe-provisioned-product-plan

<a name="service-catalog_DescribeProvisionedProductPlan_cli_topic"></a>

The following code example shows how to use describe-provisioned-product-plan.

AWS CLI
To describe a provisioned product plan
The following describe-provisioned-product-plan example describes a provisioned product plan.

```
aws servicecatalog describe-provisioned-product-plan \
    --plan-id {{"plan-g7iwsaf3mxxxx"}}
```
Output:

```
{
    "ProvisionedProductPlanDetails": {
        "CreatedTime": "2025-11-09T18:09:37.808000-06:00",
        "PathId": "lpv3-y3fnkeslpxxxx",
        "ProductId": "prod-cfrfxmraxxxxx",
        "PlanName": "test-plan",
        "PlanId": "plan-g7iwsaf3mxxxx",
        "ProvisionProductId": "pp-mkbnbztzxxxxx",
        "ProvisionProductName": "test-pp",
        "PlanType": "CLOUDFORMATION",
        "ProvisioningArtifactId": "pa-7wz4cu5cxxxxx",
        "Status": "CREATE_SUCCESS",
        "UpdatedTime": "2025-11-09T18:09:46.524000-06:00",
        "Tags": []
    }
}
```
For more information, see [Creating a launch plan](https://docs.aws.amazon.com/servicecatalog/latest/userguide/launch-plan.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [DescribeProvisionedProductPlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-provisioned-product-plan.html) in *AWS CLI Command Reference*.

## describe-provisioned-product

<a name="service-catalog_DescribeProvisionedProduct_cli_topic"></a>

The following code example shows how to use describe-provisioned-product.

AWS CLI
To describe a provisioned product
The following describe-provisioned-product example displays details for the specified provisioned product.

```
aws servicecatalog describe-provisioned-product \
    --id {{pp-dpom27bm4abcd}}
```
Output:

```
{
    "ProvisionedProductDetail": {
        "Status": "ERROR",
        "CreatedTime": 1577222793.358,
        "Arn": "arn:aws:servicecatalog:us-west-2:123456789012:stack/mytestppname3/pp-dpom27bm4abcd",
        "Id": "pp-dpom27bm4abcd",
        "StatusMessage": "AmazonCloudFormationException  Parameters: [KeyName] must have values (Service: AmazonCloudFormation; Status Code: 400; Error Code: ValidationError; Request ID: a1b2c3d4-5678-90ab-cdef-EXAMPLE11111)",
        "IdempotencyToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "LastRecordId": "rec-tfuawdjovzxge",
        "Type": "CFN_STACK",
        "Name": "mytestppname3"
    },
    "CloudWatchDashboards": []
}
```
For more information, see [Managing Provisioned Products](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/provisioned-products.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DescribeProvisionedProduct](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-provisioned-product.html) in *AWS CLI Command Reference*.
