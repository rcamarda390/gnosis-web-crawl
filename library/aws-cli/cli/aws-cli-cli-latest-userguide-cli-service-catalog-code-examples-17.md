---
title: "Service Catalog examples using AWS CLI: search-products"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: search-products."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-18.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: search-products.

## search-products

<a name="service-catalog_SearchProducts_cli_topic"></a>

The following code example shows how to use search-products.

AWS CLI
To get information about the products to which the caller has access
The following search-products example gets all the products the caller has access to.

```
aws servicecatalog search-products
```
Output:

```
{
    "ProductViewSummaries": [
        {
            "Id": "prodview-5uksdh4xxxxxx",
            "ProductId": "prod-j6fu3hxxxxxxxx",
            "Name": "TestSC",
            "Owner": "test",
            "ShortDescription": "",
            "Type": "CLOUD_FORMATION_TEMPLATE",
            "Distributor": "",
            "HasDefaultPath": false,
            "SupportEmail": "",
            "SupportDescription": "",
            "SupportUrl": ""
        },
        {
            "Id": "prodview-3kfoaabxxxxxx",
            "ProductId": "prod-j6pd3xxxxxxxx",
            "Name": "TestProduct",
            "Owner": "test_owner",
            "ShortDescription": "",
            "Type": "CLOUD_FORMATION_TEMPLATE",
            "Distributor": "",
            "HasDefaultPath": false,
            "SupportEmail": "",
            "SupportDescription": "",
            "SupportUrl": ""
        }
    ]
}
```
For more information, see [Managing Products](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_products.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [SearchProducts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/search-products.html) in *AWS CLI Command Reference*.

## search-provisioned-products

<a name="service-catalog_SearchProvisionedProducts_cli_topic"></a>

The following code example shows how to use search-provisioned-products.

AWS CLI
To search provisioned products
The following search-provisioned-products example searches for provisioned products matching the specified product ID, using a JSON file to pass parameters.

```
aws servicecatalog search-provisioned-products \
    --cli-input-json {{file://search-provisioned-products-input.json}}
```
Contents of search-provisioned-products-input.json:

```
{
    "Filters": {
        "SearchQuery": [
            "prod-tcjvfz3syn2rg"
        ]
    }
}
```
Output:
