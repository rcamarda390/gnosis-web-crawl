---
title: "AWS Price List examples using AWS CLI: get-attribute-values"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pricing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Price List examples using AWS CLI: get-attribute-values."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pricing-code-examples.md
---

# AWS Price List examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pricing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Price List examples using AWS CLI: get-attribute-values.

## get-attribute-values

<a name="pricing_GetAttributeValues_cli_topic"></a>

The following code example shows how to use get-attribute-values.

AWS CLI
To retrieve a list of attribute values
The following get-attribute-values example retrieves a list of values available for the given attribute.

```
aws pricing get-attribute-values \
    --service-code {{AmazonEC2}} \
    --attribute-name {{volumeType}} \
    --max-items {{2}}
```
Output:

```
{
    "NextToken": "eyJOZXh0VG9rZW4iOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAyfQ==",
    "AttributeValues": [
        {
            "Value": "Cold HDD"
        },
        {
            "Value": "General Purpose"
        }
    ]
}
```
For more information, see [Finding services and products using AWS Price List Query API](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/using-price-list-query-api.html) in the *AWS Billing User Guide*.
+  For API details, see [GetAttributeValues](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pricing/get-attribute-values.html) in *AWS CLI Command Reference*.

## get-products

<a name="pricing_GetProducts_cli_topic"></a>

The following code example shows how to use get-products.

AWS CLI
To retrieve a list of products
The following get-products example retrieves a list of products that match the given criteria.

```
aws pricing get-products \
    --filters {{file://filters.json}} \
    --format-version {{aws_v1}} \
    --max-results {{1}} \
    --service-code {{AmazonEC2}}
```
Contents of filters.json:

```
[
    {
        "Type": "TERM_MATCH",
        "Field": "ServiceCode",
        "Value": "AmazonEC2"
    },
    {
        "Type": "TERM_MATCH",
        "Field": "volumeType",
        "Value": "Provisioned IOPS"
    }
]
```
Output:

## get-products (cont. 1)

```
{
    "FormatVersion": "aws_v1",
    "NextToken": "WGDY7ko8fQXdlaUZVdasFQ==:RVSagyIFn770XQOzdUIcO9BY6ucBG9itXAZGZF/zioUzOsUKh6PCcPWaOyPZRiMePb986TeoKYB9l55fw/CyoMq5ymnGmT1Vj39TljbbAlhcqnVfTmPIilx8Uy5bdDaBYy/e/2Ofw9Edzsykbs8LTBuNbiDQ+BBds5yeI9AQkUepruKk3aEahFPxJ55kx/zk",
    "PriceList": [
        "{\"product\":{\"productFamily\":\"Storage\",\"attributes\":{\"storageMedia\":\"SSD-backed\",\"maxThroughputvolume\":\"320 MB/sec\",\"volumeType\":\"Provisioned IOPS\",\"maxIopsvolume\":\"20000\",\"servicecode\":\"AmazonEC2\",\"usagetype\":\"APS1-EBS:VolumeUsage.piops\",\"locationType\":\"AWS Region\",\"location\":\"Asia Pacific (Singapore)\",\"servicename\":\"Amazon Elastic Compute Cloud\",\"maxVolumeSize\":\"16 TiB\",\"operation\":\"\"},\"sku\":\"3MKHN58N7RDDVGKJ\"},\"serviceCode\":\"AmazonEC2\",\"terms\":{\"OnDemand\":{\"3MKHN58N7RDDVGKJ.JRTCKXETXF\":{\"priceDimensions\":{\"3MKHN58N7RDDVGKJ.JRTCKXETXF.6YS6EN2CT7\":{\"unit\":\"GB-Mo\",\"endRange\":\"Inf\",\"description\":\"$0.138 per GB-month of Provisioned IOPS SSD (io1)  provisioned storage - Asia Pacific (Singapore)\",\"appliesTo\":[],\"rateCode\":\"3MKHN58N7RDDVGKJ.JRTCKXETXF.6YS6EN2CT7\",\"beginRange\":\"0\",\"pricePerUnit\":{\"USD\":\"0.1380000000\"}}},\"sku\":\"3MKHN58N7RDDVGKJ\",\"effectiveDate\":\"2018-08-01T00:00:00Z\",\"offerTermCode\":\"JRTCKXETXF\",\"termAttributes\":{}}}},\"version\":\"20180808005701\",\"publicationDate\":\"2018-08-08T00:57:01Z\"}"
    ]
}
```
For more information, see [Finding services and products using AWS Price List Query API](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/using-price-list-query-api.html) in the *AWS Billing User Guide*.
+  For API details, see [GetProducts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pricing/get-products.html) in *AWS CLI Command Reference*.
