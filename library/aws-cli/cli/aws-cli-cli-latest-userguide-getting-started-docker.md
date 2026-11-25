---
title: "Running the official Amazon ECR Public or Docker images for the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Running the official Amazon ECR Public or Docker images for the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker-2.md
---

# Running the official Amazon ECR Public or Docker images for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running the official Amazon ECR Public or Docker images for the AWS CLI.

This topic describes how to run, version control, and configure the AWS CLI version 2 on Docker using either the official Amazon Elastic Container Registry Public (Amazon ECR Public) or Docker Hub image. For more information on how to use Docker, see [Docker's documentation](https://docs.docker.com/).

Official images provide isolation, portability, and security that AWS directly supports and maintains. This enables you to use the AWS CLI version 2 in a container-based environment without having to manage the installation yourself.

Topics
+ Prerequisites
+ Deciding between Amazon ECR Public and Docker Hub
+ Run the official AWS CLI version 2 images
+ Notes on interfaces and backwards compatibility of the official images
+ Use specific versions and tags
+ Update to the latest official image
+ Share host files, credentials, environment variables, and configuration
+ Shorten the docker run command

## Prerequisites

<a name="cliv2-docker-prereq"></a>

You must have Docker installed. For installation instructions, see the [Docker website](https://docs.docker.com/install/).

To verify your installation of Docker, run the following command and confirm there is an output.

```
$ docker --version
Docker version 19.03.1
```

## Deciding between Amazon ECR Public and Docker Hub

<a name="cliv2-docker-versus"></a>

We recommend using Amazon ECR Public over Docker Hub for AWS CLI images. Docker Hub has stricter rate limiting for public consumers which can cause throttling issues. In addition, Amazon ECR Public replicates images in more than one region to provide strong availability and handle region outage issues.

For more information on Docker Hub rate limiting see [Understanding Docker Hub Rate Limiting](https://www.docker.com/increase-rate-limits/) on the *Docker* website.

## Run the official AWS CLI version 2 images

<a name="cliv2-docker-install"></a>

 The first time you use the docker run command, the latest image is downloaded to your computer. Each subsequent use of the docker run command runs from your local copy.

To run the AWS CLI version 2 Docker images, use the docker run command.

#### [ Amazon ECR Public ]

The official AWS CLI version 2 Amazon ECR Public image is hosted on Amazon ECR Public in the [aws-cli/aws-cli repository](https://gallery.ecr.aws/aws-cli/aws-cli).

```
$ docker run --rm -it public.ecr.aws/aws-cli/aws-cli {{command}}
```

#### [ Docker Hub ]

The official AWS CLI version 2 Docker image is hosted on Docker Hub in the amazon/aws-cli repository.

```
$ docker run --rm -it amazon/aws-cli {{command}}
```

This is how the command functions:
+ docker run --rm -it {{repository/name}} – The equivalent of the aws executable. Each time you run this command, Docker spins up a container of your downloaded image, and executes your aws command. By default, the image uses the latest version of the AWS CLI version 2.

  For example, to call the aws --version command in Docker, you run the following.

#### [ Amazon ECR Public ]

  ```
  $ docker run --rm -it public.ecr.aws/aws-cli/aws-cli --version
  aws-cli/2.27.41 Python/3.7.3 Linux/4.9.184-linuxkit botocore/2.4.5dev10
  ```

#### [ Docker Hub ]

  ```
  $ docker run --rm -it amazon/aws-cli --version
  aws-cli/2.27.41 Python/3.7.3 Linux/4.9.184-linuxkit botocore/2.4.5dev10
  ```
