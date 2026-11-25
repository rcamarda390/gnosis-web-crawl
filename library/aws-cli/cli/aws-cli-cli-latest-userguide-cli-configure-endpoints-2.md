---
title: "Using endpoints in the AWS CLI: Set to use FIPs endpoints for all AWS services"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using endpoints in the AWS CLI: Set to use FIPs endpoints for all AWS services."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-3.md
---

# Using endpoints in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using endpoints in the AWS CLI: Set to use FIPs endpoints for all AWS services.

## Set to use FIPs endpoints for all AWS services

<a name="endpoints-fips"></a>

To route requests for all services to use FIPs endpoints, use one of the following:
+ AWS\_USE\_FIPS\_ENDPOINT environment variable.

#### [ Linux or macOS ]

  ```
  $ export AWS_USE_FIPS_ENDPOINT={{true}}
  ```

#### [ Windows Command Prompt ]

  To set for all sessions

  ```
  C:\> setx AWS_USE_FIPS_ENDPOINT {{true}}
  ```

  To set for current session only

  ```
  C:\> set AWS_USE_FIPS_ENDPOINT={{true}}
  ```

#### [ PowerShell ]

  ```
  PS C:\> $Env:AWS_USE_FIPS_ENDPOINT="{{true}}"
  ```

+ use\_fips\_endpoint file setting.

  ```
  use_fips_endpoint = true
  ```

Some AWS services offer endpoints that support [Federal Information Processing Standard (FIPS) 140-2](http://aws.amazon.com/compliance/fips/) in some AWS Regions. When the AWS service supports FIPS, this setting specifies what FIPS endpoint the AWS CLI should use . Unlike standard AWS endpoints, FIPS endpoints use a TLS software library that complies with FIPS 140-2. These endpoints might be required by enterprises that interact with the United States government.

If this setting is enabled, but a FIPS endpoint does not exist for the service in your AWS Region, the AWS command may fail. In this case, manually specify the endpoint to use in the command using the --endpoint-url option or use service-specific endpoints.

For more information on specifying FIPS endpoints by AWS Region, see [FIPS Endpoints by Service](https://aws.amazon.com/compliance/fips/).

## Set to use dual-stack endpoints for all AWS services

<a name="endpoints-dual-stack"></a>

To route requests for all services to use dual-stack endpoints when available, use one of the following settings:
+ AWS\_USE\_DUALSTACK\_ENDPOINT environment variable.

#### [ Linux or macOS ]

  ```
  $ export AWS_USE_DUALSTACK_ENDPOINT={{true}}
  ```

#### [ Windows Command Prompt ]

  To set for all sessions

  ```
  C:\> setx AWS_USE_DUALSTACK_ENDPOINT {{true}}
  ```

  To set for current session only

  ```
  C:\> set AWS_USE_DUALSTACK_ENDPOINT={{true}}
  ```

#### [ PowerShell ]

  ```
  PS C:\> $Env:AWS_USE_DUALSTACK_ENDPOINT="{{true}}"
  ```

+ use\_dualstack\_endpoint file setting.

  ```
  use_dualstack_endpoint = true
  ```

Enables the use of dual-stack endpoints to send AWS requests. To learn more about dual-stack endpoints, which support both IPv4 and IPv6 traffic, see [Using Amazon S3 dual-stack endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/dual-stack-endpoints.html) in the *Amazon Simple Storage Service User Guide*. Dual-stack endpoints are available for some services in some regions. If a dual-stack endpoint does not exist for the service or AWS Region, the request fails. This is disabled by default.
