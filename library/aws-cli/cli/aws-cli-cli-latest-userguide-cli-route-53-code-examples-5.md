---
title: "Route 53 examples using AWS CLI: create-hosted-zone"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 examples using AWS CLI: create-hosted-zone."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-6.md
---

# Route 53 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 examples using AWS CLI: create-hosted-zone.

## create-hosted-zone

<a name="route-53_CreateHostedZone_cli_topic"></a>

The following code example shows how to use create-hosted-zone.

AWS CLI
To create a hosted zone
The following create-hosted-zone example adds a hosted zone named example.com using the caller reference 2014-04-01-18:47. The optional comment includes a space, so it must be enclosed in quotation marks.

```
aws route53 create-hosted-zone \
    --name {{example.com}} \
    --caller-reference {{2014-04-01-18:47}} \
    --hosted-zone-config Comment="command-line version"
```
Output:

```
{
    "Location": "https://route53.amazonaws.com/2013-04-01/hostedzone/Z1D633PJEXAMPLE",
    "HostedZone": {
        "Id": "/hostedzone/Z1D633PJEXAMPLE",
        "Name": "example.com.",
        "CallerReference": "2014-04-01-18:47",
        "Config": {
            "Comment": "command-line version",
            "PrivateZone": false
        },
        "ResourceRecordSetCount": 2
    },
    "ChangeInfo": {
        "Id": "/change/C1PA6795EXAMPLE",
        "Status": "PENDING",
        "SubmittedAt": "2014-04-01T18:47:10.123Z"
    },
    "DelegationSet": {
        "NameServers": [
            "ns-2048.awsdns-64.com",
            "ns-2049.awsdns-65.net",
            "ns-2050.awsdns-66.org",
            "ns-2051.awsdns-67.co.uk"
        ]
    }
}
```
For more information, see [Creating a public hosted zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/CreatingHostedZone.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [CreateHostedZone](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/create-hosted-zone.html) in *AWS CLI Command Reference*.

## delete-health-check

<a name="route-53_DeleteHealthCheck_cli_topic"></a>

The following code example shows how to use delete-health-check.

AWS CLI
To delete a health check
The following delete-health-check example deletes the health check with a health-check-id of a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.

```
aws route53 delete-health-check \
    --health-check-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Deleting health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-deleting.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DeleteHealthCheck](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/delete-health-check.html) in *AWS CLI Command Reference*.

## delete-hosted-zone

<a name="route-53_DeleteHostedZone_cli_topic"></a>

The following code example shows how to use delete-hosted-zone.

AWS CLI
To delete a hosted zone
The following delete-hosted-zone example deletes the hosted zone with an id of Z36KTIQEXAMPLE.

```
aws route53 delete-hosted-zone \
    --id {{Z36KTIQEXAMPLE}}
```
Output:

```
{
    "ChangeInfo": {
        "Id": "/change/C2682N5HEXAMPLE",
        "Status": "PENDING",
        "SubmittedAt": "2014-04-01T19:12:45.384Z"
    }
}
```
For more information, see [Deleting a public hosted zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DeleteHostedZone.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DeleteHostedZone](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/delete-hosted-zone.html) in *AWS CLI Command Reference*.
