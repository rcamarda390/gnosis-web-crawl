---
title: "Route 53 examples using AWS CLI: list-health-checks"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 examples using AWS CLI: list-health-checks."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-8.md
---

# Route 53 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 examples using AWS CLI: list-health-checks.

## list-health-checks

<a name="route-53_ListHealthChecks_cli_topic"></a>

The following code example shows how to use list-health-checks.

AWS CLI
To list the health checks associated with the current AWS account
The following list-health-checks example lists detailed information about the first 100 health checks that are associated with the current AWS account.

```
aws route53 list-health-checks
```
Output:

```
{
    "HealthChecks": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "CallerReference": "2014-04-01-18:47",
            "HealthCheckConfig": {
                "IPAddress": "192.0.2.44",
                "Port": 80,
                "Type": "HTTP",
                "ResourcePath": "/docs/route53-health-check.html",
                "FullyQualifiedDomainName": "example.com",
                "RequestInterval": 30,
                "FailureThreshold": 3,
                "MeasureLatency": false,
                "Inverted": false,
                "Disabled": false,
                "EnableSNI": false
            },
            "HealthCheckVersion": 1
        }
    ]
}
```
If you have more than 100 health checks, or if you want to list them in groups smaller than 100, include the --maxitems parameter. For example, to list health checks one at a time, use the following command.

```
aws route53 list-health-checks \
    --max-items {{1}}
```
To view the next health check, take the value of NextToken from the response to the previous command, and include it in the --starting-token parameter, as shown in the following example.

## list-health-checks (cont. 1)

```
aws route53 list-health-checks \
    --max-items {{1}} \
    --starting-token {{Z3M3LMPEXAMPLE}}
```
For more information, see [Creating, updating, and deleting health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-deleting.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListHealthChecks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/list-health-checks.html) in *AWS CLI Command Reference*.

## list-hosted-zones-by-name

<a name="route-53_ListHostedZonesByName_cli_topic"></a>

The following code example shows how to use list-hosted-zones-by-name.

AWS CLI
Example 1: To list hosted zones ordered by domain name
The following list-hosted-zones-by-name example lists up to 100 hosted zones ordered by domain name.

```
aws route53 list-hosted-zones-by-name
```
Output:

```
{
    "HostedZones": [
        {
            "ResourceRecordSetCount": 2,
            "CallerReference": "test20150527-2",
            "Config": {
                "Comment": "test2",
                "PrivateZone": false
            },
            "Id": "/hostedzone/Z119WBBTVP5WFX",
            "Name": "2.example.com."
        },
        {
            "ResourceRecordSetCount": 2,
            "CallerReference": "test20150527-1",
            "Config": {
                "Comment": "test",
                "PrivateZone": false
            },
            "Id": "/hostedzone/Z3P5QSUBK4POTI",
            "Name": "www.example.com."
        }
    ],
    "IsTruncated": false,
    "MaxItems": "100"
}
```
Example 2: To list hosted zones beginning with a specified domain name
The following list-hosted-zones-by-name example lists hosted zones ordered by name, beginning with www.example.com.

```
aws route53 list-hosted-zones-by-name \
    --dns-name {{www.example.com}}
```
Output:
