---
title: "API Gateway examples using AWS CLI: get-export"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use API Gateway examples using AWS CLI: get-export."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-api-gateway-code-examples-19.md
---

# API Gateway examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_api-gateway_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use API Gateway examples using AWS CLI: get-export.

## get-export

<a name="api-gateway_GetExport_cli_topic"></a>

The following code example shows how to use get-export.

AWS CLI
Example 1: To get the JSON Swagger template for a stage
The following get-export example gets the JSON Swagger template for the dev stage and saves it to a file.

```
aws apigateway get-export {{/path/to/filename.json}} \
    --rest-api-id {{a1b2c3d4e5}} \
    --stage-name {{dev}} \
    --export-type {{swagger}}
```
Output:

```
{
    "contentType": "application/octet-stream",
    "contentDisposition": "attachment; filename=\"swagger_2016-02-22_23-52Z.json\""
}
```
For more information, see [Export a REST API from API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-export-api.html) in the *Amazon API Gateway Developer Guide*.
Example 2: To get the JSON Swagger template \+ API Gateway Extensions for a stage
The following get-export example gets the JSON Swagger template with API Gateway Extensions for the dev stage and saves it to a file.

```
aws apigateway get-export {{/path/to/filename.json}} \
    --parameters extensions='integrations' \
    --rest-api-id {{a1b2c3d4e5}} \
    --stage-name {{dev}} \
    --export-type {{swagger}}
```
Output:

```
{
    "contentType": "application/octet-stream",
    "contentDisposition": "attachment; filename=\"swagger_2016-02-22_23-52Z.json\""
}
```
For more information, see [Export a REST API from API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-export-api.html) in the *Amazon API Gateway Developer Guide*.
Example 3: To get the JSON Swagger template \+ Postman Extensions for a stage
The following get-export example gets the JSON Swagger template with Postman Extensions for the dev stage and saves it to a file.

```
aws apigateway get-export {{/path/to/filename.json}} \
    --parameters extensions='postman' \
    --rest-api-id {{a1b2c3d4e5}} \
    --stage-name {{dev}} \
    --export-type {{swagger}}
```
Output:

## get-export (cont. 1)

```
{
    "contentType": "application/octet-stream",
    "contentDisposition": "attachment; filename=\"swagger_2016-02-22_23-52Z.json\""
}
```
For more information, see [Export a REST API from API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-export-api.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetExport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-export.html) in *AWS CLI Command Reference*.

## get-integration-response

<a name="api-gateway_GetIntegrationResponse_cli_topic"></a>

The following code example shows how to use get-integration-response.

AWS CLI
To get the integration response configuration for a HTTP method defined under a REST API's resource
The following get-integration-response example gets the integration response configuration for the 200 status code of the GET method defined under a REST API's resource.

```
aws apigateway get-integration-response \
    --rest-api-id {{1234123412}} \
    --resource-id {{y9h6rt}} \
    --http-method {{GET}} \
    --status-code {{200}}
```
Output:

```
{
    "statusCode": "200",
    "responseTemplates": {
        "application/json": null
    }
}
```
For more information, see [Set up an integration response in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-integration-settings-integration-response.html) in the *Amazon API Gateway Developer Guide*.
+  For API details, see [GetIntegrationResponse](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apigateway/get-integration-response.html) in *AWS CLI Command Reference*.
