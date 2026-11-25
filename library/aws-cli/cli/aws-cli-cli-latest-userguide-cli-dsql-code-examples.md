---
title: "Aurora DSQL examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dsql_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Aurora DSQL examples using AWS CLI."
relates_to:
---

# Aurora DSQL examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dsql_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aurora DSQL examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Aurora DSQL.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

### generate-db-connect-auth-token
<a name="dsql_GenerateDbConnectAuthToken_cli_topic"></a>

The following code example shows how to use generate-db-connect-auth-token.

AWS CLI
To generate an IAM authentication token
The following generate-db-connect-auth-token example generates IAM authentication token to connect to a database.

```
aws dsql generate-db-connect-auth-token \
    --hostname {{abc0def1baz2quux3quuux4.dsql.us-west-2.on.aws}} \
    --region {{us-west-2}} \
    --expires-in {{3600}}
```
Output:

```
'abc0def1baz2quux3quuux4.dsql.us-west-2.on.aws/?Action=DbConnect&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=access_key%2F20241107%2Fus-east-1%2Fdsql%2Faws4_request&X-Amz-Date=20241107T173933Z&X-Amz-Expires=3600&X-Amz-SignedHeaders=host&X-Amz-Signature=b53dae15763139d6a5af5e318b117ff6e66c5ee859b14d44697d159cbe996077'
```
For more information, see [Generating an authentication token in Amazon Aurora DSQL](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/SECTION_authentication-token.html) in the *Amazon Aurora DSQL User Guide*.
+  For API details, see [GenerateDbConnectAuthToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dsql/generate-db-connect-auth-token.html) in *AWS CLI Command Reference*.
