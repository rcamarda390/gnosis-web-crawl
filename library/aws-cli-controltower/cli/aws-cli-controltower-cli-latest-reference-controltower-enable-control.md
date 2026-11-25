---
title: "enable-control"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/enable-control.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use enable-control."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-enable-control-2.md
---

# enable-control

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/enable-control.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use enable-control.

## Description

This API call activates a control. It starts an asynchronous operation that creates Amazon Web Services resources on the specified organizational unit and the accounts it contains. The resources created will vary according to the control that you specify. For usage examples, see the  Controls Reference Guide [https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short).html__ .

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/controltower-2018-05-10/EnableControl)

enable-control uses document type values. Document types follow the JSON data model where valid values are: strings, numbers, booleans, null, arrays, and objects. For command input, options and nested parameters that are labeled with the type document must be provided as JSON. Shorthand syntax does not support document types.

## Synopsis

```
  enable-control
--control-identifier <value>
--target-identifier <value>
[--tags <value>]
[--parameters <value>]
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

--control-identifier (string) [required]

The ARN of the control. Only Strongly recommended and Elective controls are permitted, with the exception of the Region deny control. For information on how to find the controlIdentifier , see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html) .

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

--target-identifier (string) [required]

The ARN of the organizational unit. For information on how to find the targetIdentifier , see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html) .

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

--tags (map)

Tags to be applied to the EnabledControl resource.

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

--parameters (list)

A list of input parameter values, which are specified to configure the control when you enable it.

(structure)

A key/value pair, where Key is of type String and Value is of type Document .

key -> (string) [required]

The key of a key/value pair.

value -> (document) [required]

The value of a key/value pair.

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

--cli-input-json | --cli-input-yaml (string) Reads arguments from the JSON string provided. The JSON string follows the format provided by --generate-cli-skeleton. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with --cli-input-yaml.

## Options (cont. 1)

--generate-cli-skeleton (string) Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value input, prints a sample input JSON that can be used as an argument for --cli-input-json. Similarly, if provided yaml-input it will print a sample input YAML that can be used with --cli-input-yaml. If provided with the value output, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated.
