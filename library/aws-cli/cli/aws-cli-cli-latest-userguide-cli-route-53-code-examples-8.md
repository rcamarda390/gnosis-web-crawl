---
title: "Route 53 examples using AWS CLI: list-hosted-zones-by-name (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 examples using AWS CLI: list-hosted-zones-by-name (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-9.md
---

# Route 53 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 examples using AWS CLI: list-hosted-zones-by-name (cont. 1).

## list-hosted-zones-by-name (cont. 1)

```
{
    "HostedZones": [
        {
            "ResourceRecordSetCount": 2,
            "CallerReference": "mwunderl20150527-1",
            "Config": {
                "Comment": "test",
                "PrivateZone": false
            },
            "Id": "/hostedzone/Z3P5QSUBK4POTI",
            "Name": "www.example.com."
        }
    ],
    "DNSName": "www.example.com",
    "IsTruncated": false,
    "MaxItems": "100"
}
```
For more information, see [Listing public hosted zones](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ListInfoOnHostedZone.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListHostedZonesByName](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/list-hosted-zones-by-name.html) in *AWS CLI Command Reference*.

## list-hosted-zones

<a name="route-53_ListHostedZones_cli_topic"></a>

The following code example shows how to use list-hosted-zones.

AWS CLI
To list the hosted zones associated with the current AWS account
The following list-hosted-zones example lists summary information about the first 100 hosted zones that are associated with the current AWS account.

```
aws route53 list-hosted-zones
```
Output:

```
{
    "HostedZones": [
        {
            "Id": "/hostedzone/Z1R8UBAEXAMPLE",
            "Name": "example.com.",
            "CallerReference": "2014-04-01-18:47",
            "Config": {
                "Comment": "command-line version",
                "PrivateZone": false
            },
            "ResourceRecordSetCount": 2
        }
    ]
}
```
If you have more than 100 hosted zones, or if you want to list them in groups smaller than 100, include the --max-items parameter. For example, to list hosted zones one at a time, use the following command.

```
aws route53 list-hosted-zones \
    --max-items {{1}}
```
To view information about the next hosted zone, take the value of NextToken from the response to the previous command, and include it in the --starting-token parameter, as shown in the following example.

```
aws route53 list-hosted-zones \
    --max-items {{1}} \
    --starting-token {{Z3M3LMPEXAMPLE}}
```
For more information, see [Listing public hosted zones](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ListInfoOnHostedZone.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListHostedZones](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/list-hosted-zones.html) in *AWS CLI Command Reference*.

## list-query-logging-configs

<a name="route-53_ListQueryLoggingConfigs_cli_topic"></a>

The following code example shows how to use list-query-logging-configs.

AWS CLI
To list query logging configurations
The following list-query-logging-configs example lists information about the first 100 query logging configurations in your AWS account, for the hosted zone Z1OX3WQEXAMPLE.

```
aws route53 list-query-logging-configs \
    --hosted-zone-id {{Z1OX3WQEXAMPLE}}
```
Output:

```
{
    "QueryLoggingConfigs": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "HostedZoneId": "Z1OX3WQEXAMPLE",
            "CloudWatchLogsLogGroupArn": "arn:aws:logs:us-east-1:123456789012:log-group:/aws/route53/example.com:*"
        }
    ]
}
```
For more information, see [Logging DNS queries](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListQueryLoggingConfigs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/list-query-logging-configs.html) in *AWS CLI Command Reference*.
