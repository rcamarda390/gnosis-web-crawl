---
title: "API Gateway HTTP and WebSocket API examples using AWS CLI: delete-routing-rule"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway HTTP and WebSocket API examples using AWS CLI: delete-routing-rule."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apigatewayv2-code-examples-8.md
---

# API Gateway HTTP and WebSocket API examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apigatewayv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway HTTP and WebSocket API examples using AWS CLI: delete-routing-rule.

## delete-routing-rule

<a name="apigatewayv2_DeleteRoutingRule_cli_topic"></a>

The following code example shows how to use delete-routing-rule.

AWS CLI
To delete a routing rule
The following delete-routing-rule example deletes a routing rule for a custom domain name.

```
aws apigatewayv2 delete-routing-rule \
    --domain-name '{{regional.example.com}}' \
    --routing-rule-id {{aaa111}}
```
This command produces no output.
For more information, see [Routing rules to connect API stages to a custom domain name for REST APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-routing-rules.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteRoutingRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-routing-rule.html) in *AWS CLI Command Reference*.

## delete-stage

<a name="apigatewayv2_DeleteStage_cli_topic"></a>

The following code example shows how to use delete-stage.

AWS CLI
To delete a stage
The following delete-stage example deletes the test stage of an API.

```
aws apigatewayv2 delete-stage \
    --api-id {{a1b2c3d4}} \
    --stage-name {{test}}
```
This command produces no output.
For more information, see [Working with stages for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-stages.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteStage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-stage.html) in *AWS CLI Command Reference*.

## delete-vpc-link

<a name="apigatewayv2_DeleteVpcLink_cli_topic"></a>

The following code example shows how to use delete-vpc-link.

AWS CLI
To delete a VPC link for an HTTP API
The following delete-vpc-link example deletes a VPC link.

```
aws apigatewayv2 delete-vpc-link \
    --vpc-link-id {{abcd123}}
```
This command produces no output.
For more information, see [Working with VPC links for HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vpc-links.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [DeleteVpcLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/delete-vpc-link.html) in *AWS CLI Command Reference*.

## export-api

<a name="apigatewayv2_ExportApi_cli_topic"></a>

The following code example shows how to use export-api.

AWS CLI
To export an OpenAPI definition of an HTTP API
The following export-api example exports an OpenAPI 3.0 definition of an API stage named prod to a YAML file named stage-definition.yaml. The exported definition file includes API Gateway extensions by default.

```
aws apigatewayv2 export-api {{stage-definition.yaml}} \
    --api-id {{a1b2c3d4}} \
    --output-type {{YAML}} \
    --specification {{OAS30}} \
    --stage-name {{prod}}
```
This command produces no output.
For more information, see [Exporting an HTTP API from API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-export.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [ExportApi](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigatewayv2/export-api.html) in *AWS CLI Command Reference*.
