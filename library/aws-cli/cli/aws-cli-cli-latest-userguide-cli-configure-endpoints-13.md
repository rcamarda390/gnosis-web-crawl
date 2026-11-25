---
title: "Using endpoints in the AWS CLI: Endpoint configuration and settings precedence"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using endpoints in the AWS CLI: Endpoint configuration and settings precedence."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints-12.md
---

# Using endpoints in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using endpoints in the AWS CLI: Endpoint configuration and settings precedence.

## Endpoint configuration and settings precedence

<a name="endpoints-precedence"></a>

Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI endpoint configuration settings take precedence in the following order:

1. The --endpoint-url command line option.

1. If enabled, the AWS\_IGNORE\_CONFIGURED\_ENDPOINT\_URLS global endpoint environment variable or profile setting ignore\_configure\_endpoint\_urls to ignore custom endpoints.

1. The value provided by a service-specific environment variable AWS\_ENDPOINT\_URL\_<SERVICE>, such as AWS_ENDPOINT_URL_DYNAMODB.

1. The values provided by the AWS\_USE\_DUALSTACK\_ENDPOINT, AWS\_USE\_FIPS\_ENDPOINT, and AWS\_ENDPOINT\_URL environment variables.

1. The AWS\_ACCOUNT\_ID\_ENDPOINT\_MODE environment variable is set to preferred or required using the Account ID in the AWS\_ACCOUNT\_ID environment variable or aws\_account\_id setting.

1. The service-specific endpoint value provided by the endpoint\_url setting within a services section of the shared config file.

1. The value provided by the endpoint\_url setting within a profile of the shared config file.

1. use\_dualstack\_endpoint, use\_fips\_endpoint, and endpoint\_url settings.

1. The account\_id\_endpoint\_mode setting is set to preferred or required using the Account ID in the AWS\_ACCOUNT\_ID environment variable or aws\_account\_id setting.

1. Any default endpoint URL for the respective AWS service is used last. For a list of the standard service endpoints available in each Region, see [AWS Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the *Amazon Web Services General Reference*.
