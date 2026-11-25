---
title: "Service Catalog examples using AWS CLI: update-constraint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: update-constraint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-20.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: update-constraint.

## update-constraint

<a name="service-catalog_UpdateConstraint_cli_topic"></a>

The following code example shows how to use update-constraint.

AWS CLI
To update a constraint
The following update-constraint example updates a constraint.

```
aws servicecatalog update-constraint \
    --id {{cons-dgdyqdqrxxxxx}} \
    --parameters '{{{"LocalRoleName": "TestLaunchRole"}}}'
```
Output:

```
{
    "ConstraintDetail": {
        "ConstraintId": "cons-dgdyqdqrxxxxx",
        "Type": "LAUNCH",
        "Description": "Launch as local role TestLaunchRole",
        "Owner": "123456789012",
        "ProductId": "prod-j6pd3hf6xxxxx",
        "PortfolioId": "port-y3fnkeslxxxxx"
    },
    "ConstraintParameters": "{\"LocalRoleName\": \"TestLaunchRole\"}",
    "Status": "CREATING"
}
```
For more information, see [Using AWS Service Catalog Constraints](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [UpdateConstraint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/update-constraint.html) in *AWS CLI Command Reference*.

## update-portfolio

<a name="service-catalog_UpdatePortfolio_cli_topic"></a>

The following code example shows how to use update-portfolio.

AWS CLI
To update a portfolio
The following update-portfolio example updates the name of the specified portfolio.

```
aws servicecatalog update-portfolio \
    --id {{port-5abcd3e5st4ei}} \
    --display-name {{"New portfolio name"}}
```
Output:

```
{
    "PortfolioDetail": {
        "DisplayName": "New portfolio name",
        "ProviderName": "provider",
        "ARN": "arn:aws:catalog:us-west-2:123456789012:portfolio/port-5abcd3e5st4ei",
        "Id": "port-5abcd3e5st4ei",
        "CreatedTime": 1559665256.348
    },
    "Tags": []
}
```
For more information, see [Managing Portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [UpdatePortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/update-portfolio.html) in *AWS CLI Command Reference*.

## update-product

<a name="service-catalog_UpdateProduct_cli_topic"></a>

The following code example shows how to use update-product.

AWS CLI
To update a product
The following update-product example updates the name and owner of the specified product.

```
aws servicecatalog update-product \
    --id {{prod-os6abc7drqlt2}} \
    --name {{"New product name"}} \
    --owner {{"Updated product owner"}}
```
Output:

```
{
    "Tags": [
        {
            "Value": "iad",
            "Key": "region"
        }
    ],
    "ProductViewDetail": {
        "ProductViewSummary": {
            "Owner": "Updated product owner",
            "ProductId": "prod-os6abc7drqlt2",
            "Distributor": "test-distributor",
            "SupportUrl": "https://aws.amazon.com",
            "Name": "New product name",
            "ShortDescription": "test-description",
            "HasDefaultPath": false,
            "Id": "prodview-6abcdgrfhvidy",
            "SupportDescription": "test-support",
            "SupportEmail": "test@amazon.com",
            "Type": "CLOUD_FORMATION_TEMPLATE"
        },
        "Status": "CREATED",
        "ProductARN": "arn:aws:catalog:us-west-2:123456789012:product/prod-os6abc7drqlt2",
        "CreatedTime": 1577136255.0
    }
}
```
For more information, see [Updating products](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/productmgmt-update.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [UpdateProduct](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/update-product.html) in *AWS CLI Command Reference*.
