---
title: "Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 12)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 12)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-7.md
---

# Configuring environment variables for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 12).

## AWS CLI supported environment variables (cont. 12)

AWS_USE_FIPS_ENDPOINT
Some AWS services offer endpoints that support [Federal Information Processing Standard (FIPS) 140-2](http://aws.amazon.com/compliance/fips/) in some AWS Regions. When the AWS service supports FIPS, this setting specifies what FIPS endpoint the AWS CLI should use . Unlike standard AWS endpoints, FIPS endpoints use a TLS software library that complies with FIPS 140-2. These endpoints might be required by enterprises that interact with the United States government. For more information see, [Set to use FIPs endpoints for all AWS services](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
If this setting is enabled, but a FIPS endpoint does not exist for the service in your AWS Region, the AWS command may fail. In this case, manually specify the endpoint to use in the command using the --endpoint-url option or use [service-specific endpoints](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
Endpoint precedence
Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI checks these endpoint settings in a particular order, and uses the endpoint setting with the highest precedence. For the endpoint precedence list, see [Endpoint configuration and settings precedence](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).

## AWS CLI supported environment variables (cont. 13)

[AWS_WEB_IDENTITY_TOKEN_FILE](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md)
Specifies the path to a file that contains an OAuth 2.0 access token or OpenID Connect ID token that is provided by an identity provider. The AWS CLI loads the contents of this file and passes it as the WebIdentityToken argument to the AssumeRoleWithWebIdentity operation.
Used with the AWS_ROLE_ARN and AWS_ROLE_SESSION_NAME environment variables.
If defined, this environment variable overrides the value for the profile setting web_identity_token_file.
For more information on using web identities, see [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).
This environment variable only applies to an assumed role with web identity provider it does not apply to the general assume role provider configuration.
