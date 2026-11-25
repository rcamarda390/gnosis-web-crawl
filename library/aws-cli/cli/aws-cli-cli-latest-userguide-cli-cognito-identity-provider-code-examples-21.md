---
title: "Amazon Cognito Identity Provider examples using AWS CLI: delete-user-pool-client"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: delete-user-pool-client."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-22.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: delete-user-pool-client.

## delete-user-pool-client

<a name="cognito-identity-provider_DeleteUserPoolClient_cli_topic"></a>

The following code example shows how to use delete-user-pool-client.

AWS CLI
To delete a user pool client
The following delete-user-pool-client example deletes a user pool client.

```
aws cognito-idp delete-user-pool-client \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --client-id {{38fjsnc484p94kpqsnet7mpld0}}
```
This command produces no output.
For more information, see [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteUserPoolClient](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-user-pool-client.html) in *AWS CLI Command Reference*.

## delete-user-pool-domain

<a name="cognito-identity-provider_DeleteUserPoolDomain_cli_topic"></a>

The following code example shows how to use delete-user-pool-domain.

AWS CLI
To delete a user pool domain
The following delete-user-pool-domain example deletes a user pool domain named my-domain.

```
aws cognito-idp delete-user-pool-domain \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --domain {{my-domain}}
```
This command produces no output.
For more information, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteUserPoolDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-user-pool-domain.html) in *AWS CLI Command Reference*.

## delete-user-pool

<a name="cognito-identity-provider_DeleteUserPool_cli_topic"></a>

The following code example shows how to use delete-user-pool.

AWS CLI
To delete a user pool
The following delete-user-pool example deletes a user pool using the user pool id, us-west-2\_aaaaaaaaa.

```
aws cognito-idp delete-user-pool \
    --user-pool-id {{us-west-2_aaaaaaaaa}}
```
This command produces no output.
For more information, see [Authenticating users with Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteUserPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-user-pool.html) in *AWS CLI Command Reference*.

## delete-user

<a name="cognito-identity-provider_DeleteUser_cli_topic"></a>

The following code example shows how to use delete-user.

AWS CLI
To delete a user
The following delete-user example deletes a user.

```
aws cognito-idp delete-user \
    --access-token {{ACCESS_TOKEN}}
```
This command produces no output.
For more information, see [Managing users in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/delete-user.html) in *AWS CLI Command Reference*.
