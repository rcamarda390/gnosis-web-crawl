---
title: "Route 53 examples using AWS CLI: list-resource-record-sets"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 examples using AWS CLI: list-resource-record-sets."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-8.md
---

# Route 53 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 examples using AWS CLI: list-resource-record-sets.

## list-resource-record-sets

<a name="route-53_ListResourceRecordSets_cli_topic"></a>

The following code example shows how to use list-resource-record-sets.

AWS CLI
To list the resource record sets in a hosted zone
The following list-resource-record-sets example lists summary information about the first 100 resource record sets in a specified hosted zone.

```
aws route53 list-resource-record-sets \
    --hosted-zone-id {{Z2LD58HEXAMPLE}}
```
Output:

```
{
    "ResourceRecordSets": [
        {
            "Name": "example.domain.",
            "Type": "NS",
            "TTL": 172800,
            "ResourceRecords": [
                {
                    "Value": "ns-2048.awsdns-64.com."
                },
                {
                    "Value": "ns-2049.awsdns-65.net."
                },
                {
                    "Value": "ns-2050.awsdns-66.org."
                },
                {
                    "Value": "ns-2051.awsdns-67.co.uk."
                }
            ]
        },
        {
            "Name": "example.domain.",
            "Type": "SOA",
            "TTL": 900,
            "ResourceRecords": [
                {
                    "Value": "ns-2048.awsdns-64.com. awsdns-hostmaster.amazon.com. 1 7200 900 1209600 86400"
                }
            ]
        }
    ]
}
```
If the hosted zone contains more than 100 resource record sets, or if you want to list them in groups smaller than 100, include the --maxitems parameter. For example, to list resource record sets one at a time, use the following command.

```
aws route53 list-resource-record-sets \
    --hosted-zone-id {{Z2LD58HEXAMPLE}} \
    --max-items {{1}}
```
To view information about the next resource record set in the hosted zone, take the value of NextToken from the response to the previous command, and include it in the --starting-token parameter, as shown in the following example.

## list-resource-record-sets (cont. 1)

```
aws route53 list-resource-record-sets \
    --hosted-zone-id {{Z2LD58HEXAMPLE}} \
    --max-items {{1}} \
    --starting-token {{Z3M3LMPEXAMPLE}}
```
To view all the resource record sets of a particular name, use the --query parameter to filter them out, as shown in the following example.

```
aws route53 list-resource-record-sets \
    --hosted-zone-id {{Z2LD58HEXAMPLE}} \
    --query {{"ResourceRecordSets[?Name == 'example.domain.']"}}
```
For more information, see [Listing records](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-listing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListResourceRecordSets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/list-resource-record-sets.html) in *AWS CLI Command Reference*.
