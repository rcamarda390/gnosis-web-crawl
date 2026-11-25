---
title: "Route 53 examples using AWS CLI: change-tags-for-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 examples using AWS CLI: change-tags-for-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-code-examples-5.md
---

# Route 53 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 examples using AWS CLI: change-tags-for-resource.

## change-tags-for-resource

<a name="route-53_ChangeTagsForResource_cli_topic"></a>

The following code example shows how to use change-tags-for-resource.

AWS CLI
Example 1: To add a tag to a health check
The following change-tags-for-resource example adds a tag named owner to a health check resource specified by ID.

```
aws route53 change-tags-for-resource \
    --resource-type {{healthcheck}} \
    --resource-id {{6233434j-18c1-34433-ba8e-3443434}} \
    --add-tags {{Key=owner,Value=myboss}}
```
This command produces no output.
Example 2: To remove a tag from a hosted zone
The following change-tags-for-resource example removes a tag named owner from a hosted zone resource specified by ID.

```
aws route53 change-tags-for-resource \
    --resource-type {{hostedzone}} \
    --resource-id {{Z1523434445}} \
    --remove-tag-keys {{owner}}
```
This command produces no output.
For more information, see [Tagging Amazon Route 53 resources](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/tagging-resources.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ChangeTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/change-tags-for-resource.html) in *AWS CLI Command Reference*.

## create-health-check

<a name="route-53_CreateHealthCheck_cli_topic"></a>

The following code example shows how to use create-health-check.

AWS CLI
To create a health check
The following create-health-check example creates a health check using the caller reference 2014-04-01-18:47 and the JSON-formatted configuration in the file C:\awscli\route53\create-health-check.json.

```
aws route53 create-health-check \
    --caller-reference {{2014-04-01-18:47}} \
    --health-check-config file://C:\awscli\route53\create-health-check.json
```
Contents of C:\awscli\route53\create-health-check.json:

```
{
    "IPAddress": "192.0.2.44",
    "Port": 80,
    "Type": "HTTP",
    "ResourcePath": "/index.html",
    "FullyQualifiedDomainName": "www.example.com",
    "RequestInterval": 30,
    "FailureThreshold": 3
}
```
JSON syntax:

```
{
    "IPAddress": "IP address of the endpoint to check",
    "Port": port on the endpoint to check--required when Type is "TCP",
    "Type": "HTTP"|"HTTPS"|"HTTP_STR_MATCH"|"HTTPS_STR_MATCH"|"TCP",
    "ResourcePath": "path of the file that you want Amazon Route 53 to request--all Types except TCP",
    "FullyQualifiedDomainName": "domain name of the endpoint to check--all Types except TCP",
    "SearchString": "if Type is HTTP_STR_MATCH or HTTPS_STR_MATCH, the string to search for in the response body from the specified resource",
    "RequestInterval": 10 | 30,
    "FailureThreshold": integer between 1 and 10
}
```
Output:

## create-health-check (cont. 1)

```
{
    "Location": "https://route53.amazonaws.com/2013-04-01/healthcheck/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "HealthCheck": {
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
}
```
To add the health check to a Route 53 resource record set, use the change-resource-record-sets command.
For more information, see [Creating and updating health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [CreateHealthCheck](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53/create-health-check.html) in *AWS CLI Command Reference*.
