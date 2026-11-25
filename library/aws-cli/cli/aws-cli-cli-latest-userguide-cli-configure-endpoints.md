---
title: "Using endpoints in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using endpoints in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-2.md
---

# Using endpoints in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using endpoints in the AWS CLI.

To connect programmatically to an AWS service, you use an endpoint. An *endpoint* is the URL of the entry point for an AWS web service. The AWS Command Line Interface (AWS CLI) automatically uses the default endpoint for each service in an AWS Region, but you can specify an alternate endpoint for your API requests.

Contents
+ Set endpoint for a single command
+ Set global endpoint for all AWS services
+ Set to use FIPs endpoints for all AWS services
+ Set to use dual-stack endpoints for all AWS services
+ Set service-specific endpoints
  + Environment variables
  + Shared config file
  + List of service-specific identifiers
+ Account-based endpoints
+ Endpoint configuration and settings precedence

## Set endpoint for a single command

<a name="endpoints-command"></a>

To override any endpoint settings or environment variables for a single command, use the --endpoint-url command line option. The following command example uses a custom Amazon S3 endpoint URL.

```
$ aws s3 ls --endpoint-url {{http://localhost:4567}}
```

## Set global endpoint for all AWS services

<a name="endpoints-global"></a>

To route requests for all services to a custom endpoint URL, use one of the following settings:
+ Environment variables:
  + AWS\_IGNORE\_CONFIGURED\_ENDPOINT\_URLS - Ignore configured endpoint URLs.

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

  + AWS\_ENDPOINT\_URL - Set global endpoint URL.

#### [ Linux or macOS ]

    ```
    $ export AWS_ENDPOINT_URL={{http://localhost:4567}}
    ```

#### [ Windows Command Prompt ]

    To set for all sessions

    ```
    C:\> setx AWS_ENDPOINT_URL {{http://localhost:4567}}
    ```

    To set for current session only

    ```
    C:\> set AWS_ENDPOINT_URL={{http://localhost:4567}}
    ```

#### [ PowerShell ]

    ```
    PS C:\> $Env:AWS_ENDPOINT_URL="{{http://localhost:4567}}"
    ```

+ The config file:
  + ignore\_configure\_endpoint\_urls - Ignore configured endpoint URLs.

    ```
    ignore_configure_endpoint_urls = true
    ```
  + endpoint\_url - Set global endpoint URL.

    ```
    endpoint_url = {{http://localhost:4567}}
    ```

Service-specific endpoints and the --endpoint-url command line option override any global endpoints.
