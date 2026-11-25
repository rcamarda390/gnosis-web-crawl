---
title: "CodeBuild examples using AWS CLI: list-builds"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeBuild examples using AWS CLI: list-builds."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codebuild-code-examples-16.md
---

# CodeBuild examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codebuild_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeBuild examples using AWS CLI: list-builds.

## list-builds

<a name="codebuild_ListBuilds_cli_topic"></a>

The following code example shows how to use list-builds.

AWS CLI
To get a list of AWS CodeBuild builds IDs.
The following list-builds example gets a list of CodeBuild IDs sorted in ascending order.

```
aws codebuild list-builds \
    --sort-order {{ASCENDING}}
```
The output includes a nextToken value which indicates that there is more output available.
Output:

```
{
    "nextToken": "4AEA6u7J...The full token has been omitted for brevity...MzY2OA==",
    "ids": [
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
    ]
}
```
Run this command again and provide the nextToken value in the previous response as a parameter to get the next part of the output. Repeat until you don't receive a nextToken value in the response.

```
aws codebuild list-builds \
    --sort-order {{ASCENDING}} \
    --next-token {{"4AEA6u7J...The full token has been omitted for brevity...MzY2OA=="}}
```
Output:

```
{
    "ids": [
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
        "codebuild-demo-project:a1b2c3d4-5678-90ab-cdef-EXAMPLE66666"
    ]
}
```
For more information, see [View a list of build IDs in AWS CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/view-build-list.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListBuilds](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-builds.html) in *AWS CLI Command Reference*.

## list-curated-environment-images

<a name="codebuild_ListCuratedEnvironmentImages_cli_topic"></a>

The following code example shows how to use list-curated-environment-images.

AWS CLI
To get a list of Docker images managed by AWS CodeBuild that you can use for your builds.
The following list-curated-environment-images example lists the Docker images managed by CodeBuild that can be used for builds.

```
aws codebuild list-curated-environment-images
```
Output:

```
{
    "platforms": [
        {
            "platform": "AMAZON_LINUX",
            "languages": [
                {
                    "language": "JAVA",
                    "images": [
                        {
                            "description": "AWS ElasticBeanstalk - Java 7 Running on Amazon Linux 64bit v2.1.3",
                            "name": "aws/codebuild/eb-java-7-amazonlinux-64:2.1.3",
                            "versions": [
                                "aws/codebuild/eb-java-7-amazonlinux-64:2.1.3-1.0.0"
                            ]
                        },
                        {
                            "description": "AWS ElasticBeanstalk - Java 8 Running on Amazon Linux 64bit v2.1.3",
                            "name": "aws/codebuild/eb-java-8-amazonlinux-64:2.1.3",
                            "versions": [
                                "aws/codebuild/eb-java-8-amazonlinux-64:2.1.3-1.0.0"
                            ]
                        }
                    ]
                }
            ]
        }
    ]
}
```
For more information, see [Docker images provided by CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-available.html) in the *AWS CodeBuild User Guide*.
+  For API details, see [ListCuratedEnvironmentImages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codebuild/list-curated-environment-images.html) in *AWS CLI Command Reference*.
