---
title: "API Gateway examples using AWS CLI: update-vpc-link"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: update-vpc-link."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-40.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: update-vpc-link.

## update-vpc-link

<a name="api-gateway_UpdateVpcLink_cli_topic"></a>

The following code example shows how to use update-vpc-link.

AWS CLI
Example 1: To update an existing VPC link name
The following update-vpc-link example updates the name of the specified VPC link.

```
aws apigateway update-vpc-link  \
    --vpc-link-id {{ab3de6}} \
    --patch-operations {{op=replace,path=/name,value=my-vpc-link}}
```
Output:

```
{
    "id": "ab3de6",
    "name": "my-vpc-link",
    "targetArns": [
        "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/net/my-lb/12a456s89aaa12345"
    ],
    "status": "AVAILABLE",
    "statusMessage": "Your vpc link is ready for use",
    "tags": {}
}
```
For more information, see [Private integration using VPC links V1 (legacy)](https://docs.aws.amazon.com/apigateway/latest/developerguide/vpc-links-v1.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To update an existing VPC link name and description
The following update-vpc-link example updates name of the specified VPC link.

```
aws apigateway update-vpc-link  \
    --vpc-link-id {{ab3de6}} \
    --patch-operations {{op=replace,path=/name,value=my-vpc-link}} op=replace,path=/description,value="My custom description"
```
Output:

```
{
    "id": "ab3de6",
    "name": "my-vpc-link",
    "description": "My custom description",
    "targetArns": [
        "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/net/my-lb/12a456s89aaa12345"
    ],
    "status": "AVAILABLE",
    "statusMessage": "Your vpc link is ready for use",
    "tags": {}
}
```
For more information, see [Private integration using VPC links V1 (legacy)](https://docs.aws.amazon.com/apigateway/latest/developerguide/vpc-links-v1.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [UpdateVpcLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/update-vpc-link.html) in *AWS CLI Command Reference*.
