---
title: "OpenSearch Service examples using AWS CLI: describe-elasticsearch-domains (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticsearch-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use OpenSearch Service examples using AWS CLI: describe-elasticsearch-domains (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticsearch-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticsearch-service-code-examples-6.md
---

# OpenSearch Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticsearch-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenSearch Service examples using AWS CLI: describe-elasticsearch-domains (cont. 2).

## describe-elasticsearch-domains (cont. 2)

For more information, see [Creating and Managing Amazon Elasticsearch Service Domains](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html) in the *Amazon Elasticsearch Service Developer Guide*.
+  For API details, see [DescribeElasticsearchDomains](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/es/describe-elasticsearch-domains.html) in *AWS CLI Command Reference*.

## describe-reserved-elasticsearch-instances

<a name="elasticsearch-service_DescribeReservedElasticsearchInstances_cli_topic"></a>

The following code example shows how to use describe-reserved-elasticsearch-instances.

AWS CLI
To view all reserved instances
The following describe-reserved-elasticsearch-instances example provides a summary of all instances you have reserved in a region.

```
aws es describe-reserved-elasticsearch-instances
```
Output:

```
{
    "ReservedElasticsearchInstances": [{
        "FixedPrice": 100.0,
        "ReservedElasticsearchInstanceOfferingId": "1a2a3a4a5-1a2a-3a4a-5a6a-1a2a3a4a5a6a",
        "ReservationName": "my-reservation",
        "PaymentOption": "PARTIAL_UPFRONT",
        "UsagePrice": 0.0,
        "ReservedElasticsearchInstanceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "RecurringCharges": [{
            "RecurringChargeAmount": 0.603,
            "RecurringChargeFrequency": "Hourly"
        }],
        "State": "payment-pending",
        "StartTime": 1522872571.229,
        "ElasticsearchInstanceCount": 3,
        "Duration": 31536000,
        "ElasticsearchInstanceType": "m4.2xlarge.elasticsearch",
        "CurrencyCode": "USD"
    }]
}
```
For more information, see [Reserved Instances](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/aes-ri.html) in the *Amazon Elasticsearch Service Developer Guide*.
+  For API details, see [DescribeReservedElasticsearchInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/es/describe-reserved-elasticsearch-instances.html) in *AWS CLI Command Reference*.

## list-domain-names

<a name="elasticsearch-service_ListDomainNames_cli_topic"></a>

The following code example shows how to use list-domain-names.

AWS CLI
To list all domains
The following list-domain-names example provides a quick summary of all domains in the region.

```
aws es list-domain-names
```
Output:

```
{
    "DomainNames": [{
            "DomainName": "cli-example-1"
        },
        {
            "DomainName": "cli-example-2"
        }
    ]
}
```
For more information, see [Creating and Managing Amazon Elasticsearch Service Domains](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html) in the *Amazon Elasticsearch Service Developer Guide*.
+  For API details, see [ListDomainNames](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/es/list-domain-names.html) in *AWS CLI Command Reference*.
