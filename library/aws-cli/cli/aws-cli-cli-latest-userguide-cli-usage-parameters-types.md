---
title: "Common parameter types in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Common parameter types in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-types-2.md
---

# Common parameter types in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Common parameter types in the AWS CLI.

This section describes some of the common parameter types and the typical required format.

If you are having trouble formatting a parameter for a specific command, check the help by entering help after the command name. The help for each subcommand includes an option's name and description. The option's parameter type is listed in parentheses. For more information on viewing help, see [Accessing help and resources for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-help.md).

Topics
+ String
+ Timestamp
+ List
+ Boolean
+ Integer
+ Binary / blob (binary large object) and streaming blob
+ Map
+ Document

## String

<a name="parameter-type-string"></a>

String parameters can contain alphanumeric characters, symbols, and white spaces from the [ASCII](https://wikipedia.org/wiki/ASCII) character set. Strings that contain white spaces must be surrounded by quotation marks. We recommend that you don't use symbols or white spaces other than the standard space character and to observe your terminal's [quoting rules](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) to prevent unexpected results.

Some string parameters can accept binary data from a file. See [Binary files](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-file.md) for an example.

## Timestamp

<a name="parameter-type-timestamp"></a>

Timestamps are formatted according to the [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) standard. These are often referred to as "DateTime" or "Date" parameters.

```bash
$ aws ec2 describe-spot-price-history {{--start-time 2014-10-13T19:00:00Z}}
```

Acceptable formats include:
+ {{YYYY}}-{{MM}}-{{DD}}T{{hh}}:{{mm}}:{{ss.sss}}{{TZD (UTC)}}, for example, 2014-10-01T20:30:00.000Z
+ {{YYYY}}-{{MM}}-{{DD}}T{{hh}}:{{mm}}:{{ss.sss}}{{TZD (with offset)}}, for example, 2014-10-01T12:30:00.000-08:00
+ {{YYYY}}-{{MM}}-{{DD}}, for example, 2014-10-01
+ Unix time in seconds, for example, 1412195400. This is sometimes referred to as [Unix Epoch time](https://wikipedia.org/wiki/Unix_time) and represents the number of seconds since midnight, January 1, 1970 UTC.

By default, the AWS CLI version 2 translates all *response* DateTime values to ISO 8601 format.

You can set the timestamp format by using the cli\_timestamp\_format file setting.

## List

<a name="parameter-type-list"></a>

One or more strings separated by spaces. If any of the string items contain a space, you must put quotation marks around that item. Observe your terminal's [quoting rules](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) to prevent unexpected results.

```
$ aws ec2 describe-spot-price-history {{--instance-types m1.xlarge m1.medium}}
```

## Boolean

<a name="parameter-type-boolean"></a>

Binary flag that turns an option on or off. For example, ec2 describe-spot-price-history has a Boolean --dry-run parameter that, when specified, validates the query with the service without actually running the query.

```
$ aws ec2 describe-spot-price-history {{--dry-run}}
```

The output indicates whether the command was well formed. This command also includes a --no-dry-run version of the parameter that you can use to explicitly indicate that the command should be run normally. Including it isn't necessary because this is the default behavior.

## Integer

<a name="parameter-type-integer"></a>

An unsigned, whole number.

```
$ aws ec2 describe-spot-price-history {{--max-items 5}}
```

## Binary / blob (binary large object) and streaming blob

<a name="parameter-type-blobs"></a>

In the AWS CLI, you can pass a binary value as a string directly on the command line. There are two types of blobs:
+ Blob
+ Streaming blob
