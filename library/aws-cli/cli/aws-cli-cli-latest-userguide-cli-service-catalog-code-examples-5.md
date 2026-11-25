---
title: "Service Catalog examples using AWS CLI: delete-constraint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: delete-constraint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-6.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: delete-constraint.

## delete-constraint

<a name="service-catalog_DeleteConstraint_cli_topic"></a>

The following code example shows how to use delete-constraint.

AWS CLI
To delete a constraint
The following delete-constraint example deletes a constraint.

```
aws servicecatalog delete-constraint \
    --id {{cons-7tr6gei4bxxxx}}
```
This command produces no output.
For more information, see [Using AWS Service Catalog Constraints](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [DeleteConstraint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/delete-constraint.html) in *AWS CLI Command Reference*.

## delete-portfolio-share

<a name="service-catalog_DeletePortfolioShare_cli_topic"></a>

The following code example shows how to use delete-portfolio-share.

AWS CLI
To stop sharing a portfolio with an account
The following delete-portfolio-share example stops sharing the portfolio with the specified account.

```
aws servicecatalog delete-portfolio-share \
    --portfolio-id {{port-2s6abcdq5wdh4}} \
    --account-id {{123456789012}}
```
This command produces no output.
For more information, see [Sharing and Importing Portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_sharing.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DeletePortfolioShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/delete-portfolio-share.html) in *AWS CLI Command Reference*.

## delete-portfolio

<a name="service-catalog_DeletePortfolio_cli_topic"></a>

The following code example shows how to use delete-portfolio.

AWS CLI
To delete a portfolio
The following delete-portfolio example deletes the specified portfolio.

```
aws servicecatalog delete-portfolio \
    --id {{port-abcdlx4gox4do}}
```
This command produces no output.
For more information, see [Creating and Deleting Portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/portfoliomgmt-create.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DeletePortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/delete-portfolio.html) in *AWS CLI Command Reference*.

## delete-product

<a name="service-catalog_DeleteProduct_cli_topic"></a>

The following code example shows how to use delete-product.

AWS CLI
To delete a product
The following delete-product example deletes the specified product.

```
aws servicecatalog delete-product \
    --id {{prod-abcdcek6yhbxi}}
```
This command produces no output.
For more information, see [Deleting products](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/productmgmt-delete.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DeleteProduct](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/delete-product.html) in *AWS CLI Command Reference*.

## delete-provisioned-product-plan

<a name="service-catalog_DeleteProvisionedProductPlan_cli_topic"></a>

The following code example shows how to use delete-provisioned-product-plan.

AWS CLI
To delete a provisioned product plan
The following delete-provisioned-product-plan example deletes a provisioned product plan.

```
aws servicecatalog delete-provisioned-product-plan \
    --plan-id {{plan-cuxae3z6gxxxx}}
```
This command produces no output.
For more information, see [Creating a launch plan](https://docs.aws.amazon.com/servicecatalog/latest/userguide/launch-plan.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [DeleteProvisionedProductPlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/delete-provisioned-product-plan.html) in *AWS CLI Command Reference*.
