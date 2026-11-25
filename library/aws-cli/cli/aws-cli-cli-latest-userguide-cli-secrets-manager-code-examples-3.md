---
title: "Secrets Manager examples using AWS CLI: create-secret"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_secrets-manager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Secrets Manager examples using AWS CLI: create-secret."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-secrets-manager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-secrets-manager-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-secrets-manager-code-examples-4.md
---

# Secrets Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_secrets-manager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secrets Manager examples using AWS CLI: create-secret.

## create-secret

<a name="secrets-manager_CreateSecret_cli_topic"></a>

The following code example shows how to use create-secret.

AWS CLI
Example 1: To create a secret from credentials in a JSON file
The following create-secret example creates a secret from credentials in a file. For more information, see [Loading AWS CLI parameters from a file](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-file.md) in the *AWS CLI User Guide*.

```
aws secretsmanager create-secret \
    --name {{MyTestSecret}} \
    --secret-string {{file://mycreds.json}}
```
Contents of mycreds.json:

```
{
    "engine": "mysql",
    "username": "saanvis",
    "password": "EXAMPLE-PASSWORD",
    "host": "my-database-endpoint.us-west-2.rds.amazonaws.com",
    "dbname": "myDatabase",
    "port": "3306"
}
```
Output:

```
{
    "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestSecret-a1b2c3",
    "Name": "MyTestSecret",
    "VersionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Create a secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/manage_create-basic-secret.html) in the *Secrets Manager User Guide*.
Example 2: To create a secret
The following create-secret example creates a secret with two key-value pairs. When you enter commands in a command shell, there is a risk of the command history being accessed or utilities having access to your command parameters. This is a concern if the command includes the value of a secret. For more information, see [Mitigate the risks of using command-line tools to store secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security_cli-exposure-risks.html) in the *Secrets Manager User Guide*.

```
aws secretsmanager create-secret \
    --name {{MyTestSecret}} \
    --description {{"My test secret created with the CLI."}} \
    --secret-string "{\"user\":\"diegor\",\"password\":\"EXAMPLE-PASSWORD\"}"
```
Output:

## create-secret (cont. 1)

```
{
    "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestSecret-a1b2c3",
    "Name": "MyTestSecret",
    "VersionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Create a secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/manage_create-basic-secret.html) in the *Secrets Manager User Guide*.
+  For API details, see [CreateSecret](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/secretsmanager/create-secret.html) in *AWS CLI Command Reference*.

## delete-resource-policy

<a name="secrets-manager_DeleteResourcePolicy_cli_topic"></a>

The following code example shows how to use delete-resource-policy.

AWS CLI
To delete the resource-based policy attached to a secret
The following delete-resource-policy example deletes the resource-based policy attached to a secret.

```
aws secretsmanager delete-resource-policy \
    --secret-id {{MyTestSecret}}
```
Output:

```
{
    "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestSecret-a1b2c3",
    "Name": "MyTestSecret"
}
```
For more information, see [Authentication and access control](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html) in the *Secrets Manager User Guide*.
+  For API details, see [DeleteResourcePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/secretsmanager/delete-resource-policy.html) in *AWS CLI Command Reference*.
