---
title: "Amazon Cognito Identity Provider examples using AWS CLI: update-user-pool-client (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: update-user-pool-client (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-57.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-59.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: update-user-pool-client (cont. 1).

## update-user-pool-client (cont. 1)

```
aws cognito-idp update-user-pool-client \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --client-id {{1example23456789}} \
    --client-name {{my-test-app}} \
    --refresh-token-validity {{30}} \
    --access-token-validity {{60}} \
    --id-token-validity {{60}} \
    --token-validity-units {{AccessToken=minutes,IdToken=minutes,RefreshToken=days}} \
    --read-attributes {{"address"}} {{"birthdate"}} {{"email"}} {{"email_verified"}} {{"family_name"}} {{"gender"}} {{"locale"}} {{"middle_name"}} {{"name"}} {{"nickname"}} {{"phone_number"}} {{"phone_number_verified"}} {{"picture"}} {{"preferred_username"}} {{"profile"}} {{"updated_at"}} {{"website"}} {{"zoneinfo"}} \
    --write-attributes {{"address"}} {{"birthdate"}} {{"email"}} {{"family_name"}} {{"gender"}} {{"locale"}} {{"middle_name"}} {{"name"}} {{"nickname"}} {{"phone_number"}} {{"picture"}} {{"preferred_username"}} {{"profile"}} {{"updated_at"}} {{"website"}} {{"zoneinfo"}} \
    --explicit-auth-flows {{"ALLOW_ADMIN_USER_PASSWORD_AUTH"}} {{"ALLOW_CUSTOM_AUTH"}} {{"ALLOW_REFRESH_TOKEN_AUTH"}} {{"ALLOW_USER_PASSWORD_AUTH"}} {{"ALLOW_USER_SRP_AUTH"}} \
    --supported-identity-providers {{"MySAML"}} {{"COGNITO"}} {{"Google"}} \
    --callback-urls {{"https://www.example.com"}} {{"https://app2.example.com"}} \
    --logout-urls {{"https://auth.example.com/login?client_id=1example23456789&response_type=code&redirect_uri=https%3A%2F%2Fwww.example.com"}} {{"https://example.com/logout"}} \
    --default-redirect-uri {{"https://www.example.com"}} \
    --allowed-o-auth-flows {{"code"}} {{"implicit"}} \
    --allowed-o-auth-scopes {{"openid"}} {{"profile"}} {{"aws.cognito.signin.user.admin"}} \
    --allowed-o-auth-flows-user-pool-client \
    --prevent-user-existence-errors {{ENABLED}} \
    --enable-token-revocation \
    --no-enable-propagate-additional-user-context-data \
    --auth-session-validity {{3}}
```
Output:
