---
title: "Troubleshooting errors for the AWS CLI: Invalid JSON errors"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI: Invalid JSON errors."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-10.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI: Invalid JSON errors.

## Invalid JSON errors

<a name="tshoot-invalid-json"></a>

*Example error text:*

```
$ aws dynamodb update-table \
    --provisioned-throughput {{'{"ReadCapacityUnits":15,WriteCapacityUnits":10}'}} \
    --table-name MyDDBTable
Error parsing parameter '--provisioned-throughput': Invalid JSON: Expecting property name enclosed in
double quotes: line 1 column 25 (char 24)
JSON received: {"ReadCapacityUnits":15,WriteCapacityUnits":10}
```

When you use an AWS CLI command, you receive a "Invalid JSON" error message. This is usually an error seen when you enter a command with an expected JSON format and the AWS CLI cannot read your JSON correctly.

Possible cause: You did not enter valid JSON for the AWS CLI to use
Confirm you have valid JSON entered for your command. We suggest using a JSON validator for JSON you're having issues formatting.
For more advanced JSON usage in the command line, consider using a command line JSON processor, like jq, to create JSON strings. For more information on jq, see the [jq repository](http://stedolan.github.io/jq/) on *GitHub*.
Back to top

Possible cause: Your terminal's quoting rules are preventing valid JSON being sent to the AWS CLI
Before the AWS CLI receives anything from a command, your terminal processes the command using it's own quoting and escaping rules. Due to a terminal's formatting rules, some of your JSON content may be stripped before the command is passed to the AWS CLI. When formulating commands, be sure to use your [terminal's quoting rules](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md).
To troubleshoot, use the echo command to see how the shell is handling your parameters:

```
$ echo {"ReadCapacityUnits":15,"WriteCapacityUnits":10}
ReadCapacityUnits:15 WriteCapacityUnits:10
```

## Invalid JSON errors (cont. 1)

```
$ echo '{"ReadCapacityUnits":15,"WriteCapacityUnits":10}'
{"ReadCapacityUnits":15,"WriteCapacityUnits":10}
```
Modify your command until your until valid JSON is returned.
For more in-depth troubleshooting, use the --debug parameter to view the debug logs as they'll display exactly what got passed to the AWS CLI:

```
$ aws dynamodb update-table \
    --provisioned-throughput {{'{"ReadCapacityUnits":15,WriteCapacityUnits":10}'}} \
    --table-name MyDDBTable \
    --debug
2022-07-19 22:25:07,741 - MainThread - awscli.clidriver - DEBUG - CLI version: aws-cli/1.18.147
Python/2.7.18 Linux/5.4.196-119.356.amzn2int.x86_64 botocore/1.18.6
2022-07-19 22:25:07,741 - MainThread - awscli.clidriver - DEBUG - Arguments entered to CLI:
['dynamodb', 'update-table', '--provisioned-throughput', '{"ReadCapacityUnits":15,WriteCapacityUnits":10}',
 '--table-name', 'MyDDBTable', '--debug']
```
Use your terminal's quoting rules to fix any issues your JSON input has when being sent to the AWS CLI. For more information on quoting rules, see [Using quotation marks and literals with strings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md).
If you're having issues with getting valid JSON to the AWS CLI, we recommend to bypass a terminal's quoting rules for JSON data input by using Blobs to pass your JSON data directly to the AWS CLI. For more information on Blobs, see [Blob](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-types.md).
Back to top

## Additional resources

<a name="tshoot-resources"></a>

For additional help with your AWS CLI issues, visit the [AWS CLI community](https://github.com/aws/aws-cli/issues) on *GitHub* or the [AWS re:Post community](https://repost.aws/).

Back to top
