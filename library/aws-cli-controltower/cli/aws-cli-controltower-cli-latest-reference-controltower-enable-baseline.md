---
title: "enable-baseline"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/enable-baseline.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use enable-baseline."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-enable-baseline-2.md
---

# enable-baseline

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/enable-baseline.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enable-baseline.

## Description

Enable (apply) a Baseline to a Target. This API starts an asynchronous operation to deploy resources specified by the Baseline to the specified Target. For usage examples, see  the Amazon Web Services Control Tower User Guide [https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples).html__ .

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/controltower-2018-05-10/EnableBaseline)

enable-baseline uses document type values. Document types follow the JSON data model where valid values are: strings, numbers, booleans, null, arrays, and objects. For command input, options and nested parameters that are labeled with the type document must be provided as JSON. Shorthand syntax does not support document types.

## Synopsis

```
  enable-baseline
--baseline-version <value>
[--parameters <value>]
--baseline-identifier <value>
--target-identifier <value>
[--tags <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]

```

## Options

--baseline-version (string) [required]

The specific version to be enabled of the specified baseline.

Constraints:
- min: 1
- max: 10
- pattern: \d+(?:\.\d+){0,2}

--parameters (list)

A list of key-value objects that specify enablement parameters, where key is a string and value is a document of any type.

(structure)

A key-value parameter to an EnabledBaseline resource.

key -> (string) [required]

A string denoting the parameter key.

value -> (document) [required]

A low-level Document object of any type (for example, a Java Object).

Shorthand Syntax:

```
key=string ...

```

JSON Syntax:

```
[
  {
    "key": "string",
    "value": {...}
  }
  ...
]

```

--baseline-identifier (string) [required]

The ARN of the baseline to be enabled.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

--target-identifier (string) [required]

The ARN of the target on which the baseline will be enabled. Only OUs are supported as targets.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

--tags (map)

Tags associated with input to EnableBaseline .

Constraints:
- min: 0
- max: 200

key -> (string)

Constraints:
- min: 1
- max: 128

value -> (string)

Constraints:
- min: 0
- max: 256

Shorthand Syntax:

```
KeyName1=string,KeyName2=string

```

JSON Syntax:

```
{"string": "string"
  ...}

```

--cli-input-json | --cli-input-yaml (string) Reads arguments from the JSON string provided. The JSON string follows the format provided by --generate-cli-skeleton. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with --cli-input-yaml.

## Options (cont. 1)

--generate-cli-skeleton (string) Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value input, prints a sample input JSON that can be used as an argument for --cli-input-json. Similarly, if provided yaml-input it will print a sample input YAML that can be used with --cli-input-yaml. If provided with the value output, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated.
