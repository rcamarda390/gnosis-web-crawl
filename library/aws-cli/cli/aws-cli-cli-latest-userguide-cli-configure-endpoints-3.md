---
title: "Using endpoints in the AWS CLI: Set service-specific endpoints"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using endpoints in the AWS CLI: Set service-specific endpoints."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-4.md
---

# Using endpoints in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using endpoints in the AWS CLI: Set service-specific endpoints.

## Set service-specific endpoints

<a name="endpoints-service-specific"></a>

Service-specific endpoint configuration provides the option to use a persistent endpoint of your choosing for AWS CLI requests. These settings provide flexibility to support local endpoints, VPC endpoints, and third-party local AWS development environments. Different endpoints can be used for testing and production environments. You can specify an endpoint URL for individual AWS services.

Service-specific endpoints can be specified in the following ways:
+ The command line option --endpoint-url for a single command.
+ Environment variables:
  + AWS\_IGNORE\_CONFIGURED\_ENDPOINT\_URLS - Ignore all configured endpoint URLs, unless specified on the command line.
  + AWS\_ENDPOINT\_URL\_<SERVICE> - Specifies a custom endpoint that is used for a specific service, where <SERVICE> is replace with the AWS service identifier. For all service-specific variables, see Service-specific endpoints: List of service-specific identifiers.
+ config file:
  + ignore\_configure\_endpoint\_urls - Ignore all configured endpoint URLs, unless specified using environment variables or on the command line.
  + The [services](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) section of the config file combined with the endpoint\_url file setting.

Topics
+ Environment variables
+ Shared config file
+ List of service-specific identifiers

## Service-specific endpoints: Environment variables

<a name="endpoints-service-specific-envvars"></a>

Environment variables override settings in your config file, but do not override options specified on the command line. Use environment variables if you want all profiles to use the same endpoints on your device.

The following are service-specific environment variables:
+ AWS\_IGNORE\_CONFIGURED\_ENDPOINT\_URLS - Ignore all configured endpoint URLs, unless specified on the command line.

#### [ Linux or macOS ]

  ```
  $ export AWS_IGNORE_CONFIGURED_ENDPOINT_URLS={{true}}
  ```

#### [ Windows Command Prompt ]

  To set for all sessions

  ```
  C:\> setx AWS_IGNORE_CONFIGURED_ENDPOINT_URLS {{true}}
  ```

  To set for current session only

  ```
  C:\> set AWS_IGNORE_CONFIGURED_ENDPOINT_URLS={{true}}
  ```

#### [ PowerShell ]

  ```
  PS C:\> $Env:AWS_IGNORE_CONFIGURED_ENDPOINT_URLS="{{true}}"
  ```

+ AWS\_ENDPOINT\_URL\_<SERVICE> - Specifies a custom endpoint that is used for a specific service, where <SERVICE> is replaced with the AWS service identifier. For all service-specific variables, see Service-specific endpoints: List of service-specific identifiers.

  The following environment variable examples sets an endpoint for AWS Elastic Beanstalk:

#### [ Linux or macOS ]

  ```
  $ export AWS_ENDPOINT_URL_ELASTIC_BEANSTALK={{http://localhost:4567}}
  ```

#### [ Windows Command Prompt ]

  To set for all sessions

  ```
  C:\> setx AWS_ENDPOINT_URL_ELASTIC_BEANSTALK {{http://localhost:4567}}
  ```

  To set for current session only

  ```
  C:\> set AWS_ENDPOINT_URL_ELASTIC_BEANSTALK={{http://localhost:4567}}
  ```

#### [ PowerShell ]

  ```
  PS C:\> $Env:AWS_ENDPOINT_URL_ELASTIC_BEANSTALK="{{http://localhost:4567}}"
  ```

For more information on setting environment variables, see [Configuring environment variables for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md).
