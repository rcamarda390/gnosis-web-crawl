---
title: "Service Catalog examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-2.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Service Catalog.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-portfolio-share

<a name="service-catalog_AcceptPortfolioShare_cli_topic"></a>

The following code example shows how to use accept-portfolio-share.

AWS CLI
To accept a portfolio share
The following accept-portfolio-share example accepts an offer, made by another user, to share the specified portfolio.

```
aws servicecatalog accept-portfolio-share \
    --portfolio-id {{port-2s6wuabcdefghijk}}
```
This command produces no output.
For more information, see [Sharing and Importing Portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_sharing.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [AcceptPortfolioShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/accept-portfolio-share.html) in *AWS CLI Command Reference*.

## associate-principal-with-portfolio

<a name="service-catalog_AssociatePrincipalWithPortfolio_cli_topic"></a>

The following code example shows how to use associate-principal-with-portfolio.

AWS CLI
To associate a principal with a portfolio
The following associate-principal-with-portfolio example associates a user with the specified portfolio.

```
aws servicecatalog associate-principal-with-portfolio \
    --portfolio-id {{port-2s6abcdefwdh4}} \
    --principal-arn {{arn:aws:iam::123456789012:user/usertest}} \
    --principal-type {{IAM}}
```
This command produces no output.
For more information, see [Granting Access to Users](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_users.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [AssociatePrincipalWithPortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/associate-principal-with-portfolio.html) in *AWS CLI Command Reference*.

## associate-product-with-portfolio

<a name="service-catalog_AssociateProductWithPortfolio_cli_topic"></a>

The following code example shows how to use associate-product-with-portfolio.

AWS CLI
To associate a product with a portfolio
The following associate-product-with-portfolio example associates the given product with the specified portfolio.

```
aws servicecatalog associate-product-with-portfolio \
    --product-id {{prod-3p5abcdef3oyk}} \
    --portfolio-id {{port-2s6abcdef5wdh4}}
```
This command produces no output.
For more information, see [Adding products to portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_adding-products.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [AssociateProductWithPortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/associate-product-with-portfolio.html) in *AWS CLI Command Reference*.
