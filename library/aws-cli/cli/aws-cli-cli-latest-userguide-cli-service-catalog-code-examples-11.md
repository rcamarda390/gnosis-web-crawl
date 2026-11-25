---
title: "Service Catalog examples using AWS CLI: describe-tag-option"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: describe-tag-option."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-12.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: describe-tag-option.

## describe-tag-option

<a name="service-catalog_DescribeTagOption_cli_topic"></a>

The following code example shows how to use describe-tag-option.

AWS CLI
To describe a TagOption
The following describe-tag-option example displays details for the specified TagOption.

```
aws servicecatalog describe-tag-option \
    --id {{tag-p3tej2abcd5qc}}
```
Output:

```
{
    "TagOptionDetail": {
        "Active": true,
        "Id": "tag-p3tej2abcd5qc",
        "Value": "value-3",
        "Key": "1234"
    }
}
```
For more information, see [AWS Service Catalog TagOption Library](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/tagoptions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DescribeTagOption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-tag-option.html) in *AWS CLI Command Reference*.

## disassociate-principal-from-portfolio

<a name="service-catalog_DisassociatePrincipalFromPortfolio_cli_topic"></a>

The following code example shows how to use disassociate-principal-from-portfolio.

AWS CLI
To disassociate a principal from a portfolio
The following disassociate-principal-from-portfolio example disassociates the specified principal from the portfolio.

```
aws servicecatalog disassociate-principal-from-portfolio \
    --portfolio-id {{port-2s6abcdq5wdh4}} \
    --principal-arn {{arn:aws:iam::123456789012:group/myendusers}}
```
This command produces no output.
For more information, see [Granting Access to Users](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_users.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DisassociatePrincipalFromPortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/disassociate-principal-from-portfolio.html) in *AWS CLI Command Reference*.

## disassociate-product-from-portfolio

<a name="service-catalog_DisassociateProductFromPortfolio_cli_topic"></a>

The following code example shows how to use disassociate-product-from-portfolio.

AWS CLI
To disassociate a product from a portfolio
The following disassociate-product-from-portfolio example disassociates the specified product from the portfolio.

```
aws servicecatalog disassociate-product-from-portfolio \
    --product-id {{prod-3p5abcdmu3oyk}} \
    --portfolio-id {{port-2s6abcdq5wdh4}}
```
This command produces no output.
For more information, see [Adding products to portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_adding-products.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DisassociateProductFromPortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/disassociate-product-from-portfolio.html) in *AWS CLI Command Reference*.

## disassociate-tag-option-from-resource

<a name="service-catalog_DisassociateTagOptionFromResource_cli_topic"></a>

The following code example shows how to use disassociate-tag-option-from-resource.

AWS CLI
To disassociate a TagOption from a resource
The following disassociate-tag-option-from-resource example disassociates the specified TagOption from the resource.

```
aws servicecatalog disassociate-tag-option-from-resource \
    --resource-id {{port-2s6abcdq5wdh4}} \
    --tag-option-id {{tag-p3abc2pkpz5qc}}
```
This command produces no output.
For more information, see [AWS Service Catalog TagOption Library](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/tagoptions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DisassociateTagOptionFromResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/disassociate-tag-option-from-resource.html) in *AWS CLI Command Reference*.
