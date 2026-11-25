---
title: "Using endpoints in the AWS CLI: Service-specific endpoints: Shared config file"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using endpoints in the AWS CLI: Service-specific endpoints: Shared config file."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-5.md
---

# Using endpoints in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using endpoints in the AWS CLI: Service-specific endpoints: Shared config file.

## Service-specific endpoints: Shared config file

<a name="endpoints-service-specific-config"></a>

In the shared config file, endpoint_url is used in multiple sections. To set a service-specific endpoint, use the endpoint_url setting nested under a service identifier key within a services section. For details on defining a services section in your shared config file, see [Section type: services](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

The following example uses a services section to configure a service-specific endpoint URL for Amazon S3 and a custom global endpoint used for all other services:

```
[profile {{dev1}}]
endpoint_url = {{http://localhost:1234}}
services = {{s3-specific}}

[services {{testing-s3}}]
s3 =
  endpoint_url = {{http://localhost:4567}}
```

A single profile can configure endpoints for multiple services. The following example sets the service-specific endpoint URLs for Amazon S3 and AWS Elastic Beanstalk in the same profile.

For a list of all service identifier keys to use in the services section, see List of service-specific identifiers.

```
[profile {{dev1}}]
services = {{testing-s3-and-eb}}

[services {{testing-s3-and-eb}}]
s3 =
  endpoint_url = {{http://localhost:4567}}
elastic_beanstalk =
  endpoint_url = {{http://localhost:8000}}
```

The service configuration section can be used in multiple profiles. The following example has two profiles use the same services definition:

```
[profile {{dev1}}]
output = json
services = {{testing-s3}}

[profile {{dev2}}]
output = text
services = {{testing-s3}}

[services {{testing-s3}}]
s3 =
  endpoint_url = {{https://localhost:4567}}
```

## Service-specific endpoints: List of service-specific identifiers

<a name="endpoints-service-specific-table"></a>

The AWS service identifier is based on the API model’s serviceId by replacing all spaces with underscores and lowercasing all letters.

The following table lists all service-specific identifiers, config file keys, and environment variables.

## Service-specific endpoints: List of service-specific identifiers (cont. 1)

| serviceId | Service identifier key for shared AWS config file | AWS_ENDPOINT_URL_<SERVICE> environment variable |
| --- | --- | --- |
|  AccessAnalyzer  |  accessanalyzer  |  AWS\_ENDPOINT\_URL\_ACCESSANALYZER  |
|  Account  |  account  |  AWS\_ENDPOINT\_URL\_ACCOUNT  |
|  ACM  |  acm  |  AWS\_ENDPOINT\_URL\_ACM  |
|  ACM PCA  |  acm\_pca  |  AWS\_ENDPOINT\_URL\_ACM\_PCA  |
|  Alexa For Business  |  alexa\_for\_business  |  AWS\_ENDPOINT\_URL\_ALEXA\_FOR\_BUSINESS  |
|  amp  |  amp  |  AWS\_ENDPOINT\_URL\_AMP  |
|  Amplify  |  amplify  |  AWS\_ENDPOINT\_URL\_AMPLIFY  |
|  AmplifyBackend  |  amplifybackend  |  AWS\_ENDPOINT\_URL\_AMPLIFYBACKEND  |
|  AmplifyUIBuilder  |  amplifyuibuilder  |  AWS\_ENDPOINT\_URL\_AMPLIFYUIBUILDER  |
|  API Gateway  |  api\_gateway  |  AWS\_ENDPOINT\_URL\_API\_GATEWAY  |
|  ApiGatewayManagementApi  |  apigatewaymanagementapi  |  AWS\_ENDPOINT\_URL\_APIGATEWAYMANAGEMENTAPI  |
|  ApiGatewayV2  |  apigatewayv2  |  AWS\_ENDPOINT\_URL\_APIGATEWAYV2  |
|  AppConfig  |  appconfig  |  AWS\_ENDPOINT\_URL\_APPCONFIG  |
|  AppConfigData  |  appconfigdata  |  AWS\_ENDPOINT\_URL\_APPCONFIGDATA  |
|  AppFabric  |  appfabric  |  AWS\_ENDPOINT\_URL\_APPFABRIC  |
|  Appflow  |  appflow  |  AWS\_ENDPOINT\_URL\_APPFLOW  |
|  AppIntegrations  |  appintegrations  |  AWS\_ENDPOINT\_URL\_APPINTEGRATIONS  |
|  Application Auto Scaling  |  application\_auto\_scaling  |  AWS\_ENDPOINT\_URL\_APPLICATION\_AUTO\_SCALING  |
|  Application Insights  |  application\_insights  |  AWS\_ENDPOINT\_URL\_APPLICATION\_INSIGHTS  |
|  ApplicationCostProfiler  |  applicationcostprofiler  |  AWS\_ENDPOINT\_URL\_APPLICATIONCOSTPROFILER  |
|  App Mesh  |  app\_mesh  |  AWS\_ENDPOINT\_URL\_APP\_MESH  |
|  AppRunner  |  apprunner  |  AWS\_ENDPOINT\_URL\_APPRUNNER  |
|  AppStream  |  appstream  |  AWS\_ENDPOINT\_URL\_APPSTREAM  |
|  AppSync  |  appsync  |  AWS\_ENDPOINT\_URL\_APPSYNC  |
|  ARC Zonal Shift  |  arc\_zonal\_shift  |  AWS\_ENDPOINT\_URL\_ARC\_ZONAL\_SHIFT  |
