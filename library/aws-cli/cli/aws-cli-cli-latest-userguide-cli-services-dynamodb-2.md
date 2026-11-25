---
title: "Using Amazon DynamoDB in the AWS CLI: Using DynamoDB Local"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-dynamodb.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using Amazon DynamoDB in the AWS CLI: Using DynamoDB Local."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-dynamodb.md
---

# Using Amazon DynamoDB in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-dynamodb.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Amazon DynamoDB in the AWS CLI: Using DynamoDB Local.

## Using DynamoDB Local

<a name="cli-services-dynamodb-local"></a>

In addition to DynamoDB, you can use the AWS CLI with DynamoDB Local. DynamoDB Local is a small client-side database and server that mimics the DynamoDB service. DynamoDB Local enables you to write applications that use the DynamoDB API, without manipulating any tables or data in the DynamoDB web service. Instead, all of the API actions are rerouted to a local database. This lets you save on provisioned throughput, data storage, and data transfer fees.

For more information about DynamoDB Local and how to use it with the AWS CLI, see the following sections of the [Amazon DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/):
+ [DynamoDB Local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tools.DynamoDBLocal.html)
+ [Using the AWS CLI with DynamoDB Local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tools.CLI.html#UsingWithDDBLocal)

## Resources

<a name="cli-services-dynamodb-resources"></a>

AWS CLI reference:
+ [aws dynamodb](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/index.html)
+ [aws dynamodb create-table](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/create-table.html)
+ [aws dynamodb put-item](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/put-item.html)
+ [aws dynamodb query](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/query.html)

Service reference:
+ [DynamoDB Local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tools.DynamoDBLocal.html) in the Amazon DynamoDB Developer Guide
+ [Using the AWS CLI with DynamoDB Local](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tools.CLI.html#UsingWithDDBLocal) in the Amazon DynamoDB Developer Guide
