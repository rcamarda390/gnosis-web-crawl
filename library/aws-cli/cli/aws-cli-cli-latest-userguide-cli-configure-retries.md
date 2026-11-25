---
title: "AWS CLI retries in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-retries.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CLI retries in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-retries-2.md
---

# AWS CLI retries in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-retries.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CLI retries in the AWS CLI.

This topic describes how the AWS CLI might see calls to AWS services fail due to unexpected issues. These issues can occur on the server side or might fail due to rate limiting from the AWS service you're attempting to call. These kinds of failures usually don’t require special handling and the call is automatically made again, often after a brief waiting period. The AWS CLI provides many features to assist in retrying client calls to AWS services when these kinds of errors or exceptions are experienced.

Topics
+ Available retry modes
+ Configuring a retry mode
+ Viewing logs of retry attempts

## Available retry modes

<a name="cli-usage-retries-modes"></a>

Topics
+ Standard retry mode (default)
+ Legacy retry mode
+ Adaptive retry mode

## Standard retry mode (default)

<a name="cli-usage-retries-modes-standard.title"></a>

Standard mode is a standard set of retry rules across the AWS SDKs with more functionality than legacy and is the default mode for the AWS CLI version 2. Standard mode was created for the AWS CLI version 2 and is backported to AWS CLI version 1. Standard mode’s functionality includes:
+ A default value of 2 for maximum retry attempts, making a total of 3 call attempts. This value can be overwritten through the max_attempts configuration parameter.
+ Retry attempts for the following expanded list of errors/exceptions:
  + Transient errors/exceptions
    + RequestTimeout
    + RequestTimeoutException
    + PriorRequestNotComplete
    + ConnectionError
    + HTTPClientError
  + Service-side throttling/limit errors and exceptions:
    + Throttling
    + ThrottlingException
    + ThrottledException
    + RequestThrottledException
    + TooManyRequestsException
    + ProvisionedThroughputExceededException
    + TransactionInProgressException
    + RequestLimitExceeded
    + BandwidthLimitExceeded
    + LimitExceededException
    + RequestThrottled
    + SlowDown
    + EC2ThrottledException
+ Retry attempts on nondescriptive, transient error codes. Specifically, these HTTP status codes: 500, 502, 503, 504.
+ Any retry attempt will include an exponential backoff by a base factor of 2 for a maximum backoff time of 20 seconds.

## Legacy retry mode

<a name="cli-usage-retries-legacy"></a>

Legacy mode is the default mode for the AWS CLI version 1, and uses an older retry handler with limited functionality which includes:
+ A default value of 4 for maximum retry attempts, making a total of 5 call attempts. This value can be overwritten through the max_attempts configuration parameter.
+ DynamoDB has a default value of 9 for maximum retry attempts, making a total of 10 call attempts. This value can be overwritten through the max_attempts configuration parameter.
+ Retry attempts for the following limited number of errors/exceptions:
  + General socket/connection errors:
    + ConnectionError
    + ConnectionClosedError
    + ReadTimeoutError
    + EndpointConnectionError
  + Service-side throttling/limit errors and exceptions:
    + Throttling
    + ThrottlingException
    + ThrottledException
    + RequestThrottledException
    + ProvisionedThroughputExceededException
+ Retry attempts on several HTTP status codes, including 429, 500, 502, 503, 504, and 509.
+ Any retry attempt will include an exponential backoff by a base factor of 2.
