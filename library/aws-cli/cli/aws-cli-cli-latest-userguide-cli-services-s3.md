---
title: "Using Amazon S3 in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using Amazon S3 in the AWS CLI."
relates_to:
---

# Using Amazon S3 in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Amazon S3 in the AWS CLI.

| An introduction to Amazon Simple Storage Service (Amazon S3) |
| --- |
|  [AWS Videos](https://www.youtube.com/watch?v=77lMCiiMilo)  |

You can access the features of Amazon Simple Storage Service (Amazon S3) using the AWS Command Line Interface (AWS CLI). Amazon S3 is a highly scalable and durable object storage service. Amazon S3 is designed to provide virtually unlimited storage capacity, making it an ideal solution for a wide range of data storage and management needs.

Amazon S3 allows you to store and retrieve any amount of data, from small files to large datasets, in the form of objects. Each object is stored in a container called a bucket, which can be accessed and managed through the AWS Management Console or programatically through the AWS SDKs, tools, and AWS CLI.

Including basic storage, Amazon S3 also offers a range of features including lifecycle management, versioning, scalability, and security. These integrate with other AWS services enabling you to build cloud-based solutions that scale to your needs.

The AWS CLI provides two tiers of commands for accessing Amazon S3:
+ s3 – Custom high-level commands made specifically for the AWS CLI that simplify performing common tasks, such as creating, manipulating, deleting, and syncing objects and buckets.
+ s3api – Exposes direct access to all Amazon S3 API operations which enables you to carry out advanced operations.

Topics
+ [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md)
+ [Using API-Level (s3api) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-apicommands.md)
+ [Scripting example for the Amazon S3 bucket lifecycle in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-lifecycle-example.md)
