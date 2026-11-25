---
title: "Service Catalog examples using AWS CLI: list-launch-paths"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: list-launch-paths."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-14.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: list-launch-paths.

## list-launch-paths

<a name="service-catalog_ListLaunchPaths_cli_topic"></a>

The following code example shows how to use list-launch-paths.

AWS CLI
To list launch paths
The following list-launch-paths example lists launch paths for a portfolio.

```
aws servicecatalog list-launch-paths \
    --product-id {{prod-cfrfxmraxxxxx}}
```
Output:

```
{
    "LaunchPathSummaries": [
        {
            "Id": "lpv3-y3fnkeslpxxxx",
            "ConstraintSummaries": [
                {
                    "Type": "LAUNCH"
                }
            ],
            "Tags": [],
            "Name": "TestPort"
        }
    ]
}
```
For more information, see [Granting Access to Users](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_users.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [ListLaunchPaths](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/list-launch-paths.html) in *AWS CLI Command Reference*.

## list-portfolio-access

<a name="service-catalog_ListPortfolioAccess_cli_topic"></a>

The following code example shows how to use list-portfolio-access.

AWS CLI
To list accounts with access to a portfolio
The following list-portfolio-access example lists the AWS accounts that have access to the specified portfolio.

```
aws servicecatalog list-portfolio-access \
    --portfolio-id {{port-2s6abcdq5wdh4}}
```
Output:

```
{
    "AccountIds": [
        "123456789012"
    ]
}
```
For more information, see [Sharing a Portfolio](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_sharing_how-to-share.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [ListPortfolioAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/list-portfolio-access.html) in *AWS CLI Command Reference*.

## list-portfolios-for-product

<a name="service-catalog_ListPortfoliosForProduct_cli_topic"></a>

The following code example shows how to use list-portfolios-for-product.

AWS CLI
To list portfolios associated with a product
The following list-portfolios-for-product example lists the portfolios associated with the specified product.

```
aws servicecatalog list-portfolios-for-product \
    --product-id {{prod-abcdfz3syn2rg}}
```
Output:

```
{
    "PortfolioDetails": [
        {
            "CreatedTime": 1571337221.555,
            "Id": "port-2s6abcdq5wdh4",
            "ARN": "arn:aws:catalog:us-west-2:123456789012:portfolio/port-2s6abcdq5wdh4",
            "DisplayName": "my-portfolio",
            "ProviderName": "my-provider"
        },
        {
            "CreatedTime": 1559665256.348,
            "Id": "port-5abcd3e5st4ei",
            "ARN": "arn:aws:catalog:us-west-2:123456789012:portfolio/port-5abcd3e5st4ei",
            "DisplayName": "test",
            "ProviderName": "provider-name"
        }
    ]
}
```
For more information, see [Managing Portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [ListPortfoliosForProduct](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/list-portfolios-for-product.html) in *AWS CLI Command Reference*.
