---
title: "Running the official Amazon ECR Public or Docker images for the AWS CLI: Run the official AWS CLI version 2 images (cont"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Running the official Amazon ECR Public or Docker images for the AWS CLI: Run the official AWS CLI version 2 images (cont."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker-3.md
---

# Running the official Amazon ECR Public or Docker images for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running the official Amazon ECR Public or Docker images for the AWS CLI: Run the official AWS CLI version 2 images (cont.

## Run the official AWS CLI version 2 images (cont. 1)

+ --rm – Specifies to clean up the container after the command exits.
+ -it – Specifies to open a pseudo-TTY with stdin. This enables you to provide input to the AWS CLI version 2 while it's running in a container, for example, by using the aws configure and aws help commands. When choosing whether to omit -it, consider the following:
  + If you are running scripts, -it is not needed.
  + If you are experiencing errors with your scripts, omitting -it from your Docker call might fix the issue.
  + If you are trying to pipe output, -it might cause errors and omitting -it from your Docker call might resolve this issue. If you'd like to keep the -it flag, but still would like to pipe output, disabling the [client-side pager](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination.md) the AWS CLI uses by default should resolve the issue.

For more information about the docker run command, see the [Docker reference guide](https://docs.docker.com/engine/reference/run/).

## Notes on interfaces and backwards compatibility of the official images

<a name="cliv2-docker-install-notes"></a>
+ The only tool supported on the image is the AWS CLI. Only the aws executable should ever be directly run. For example, even though less and groff are explicitly installed on the image, they should not be executed directly outside of an AWS CLI command.
+ The /aws working directory is user controlled. The image will not write to this directory, unless instructed by the user in running an AWS CLI command.
+ There are no backwards compatibility guarantees in relying on the latest tag. To guarantee backwards compatibility, you must pin to a specific <major.minor.patch> tag as those tags are immutable; they will only ever be pushed to once.

## Use specific versions and tags

<a name="cliv2-docker-upgrade"></a>

The official AWS CLI version 2 image has multiple versions you can use, starting with version 2.0.6. To run a specific version of the AWS CLI version 2, append the appropriate tag to your docker run command. The first time you use the docker run command with a tag, the latest image for that tag is downloaded to your computer. Each subsequent use of the docker run command with that tag runs from your local copy.

You can use two types of tags:
+ latest – Defines the latest version of the AWS CLI version 2 for the image. We recommend you use the latest tag when you want the latest version of the AWS CLI version 2. However, there are no backward-compatibility guarantees when relying on this tag. The latest tag is used by default in the docker run command. To explicitly use the latest tag, append the tag to the container image name.

#### [ Amazon ECR Public ]

  ```
  $ docker run --rm -it public.ecr.aws/aws-cli/aws-cli:latest {{command}}
  ```

#### [ Docker Hub ]

  ```
  $ docker run --rm -it amazon/aws-cli:latest {{command}}
  ```

+ <major.minor.patch> – Defines a specific version of the AWS CLI version 2 for the image. If you plan to use an official image in production, we recommend you use a specific version of the AWS CLI version 2 to ensure backward compatibility. For example, to run version 2.0.6, append the version to the container image name.

#### [ Amazon ECR Public ]

  ```
  $ docker run --rm -it public.ecr.aws/aws-cli/aws-cli:2.0.6 {{command}}
  ```

#### [ Docker Hub ]

  ```
  $ docker run --rm -it amazon/aws-cli:2.0.6 {{command}}
  ```

## Update to the latest official image

<a name="cliv2-docker-update"></a>

Because the latest image is downloaded to your computer only the first time you use the docker run command, you need to manually pull an updated image. To manually update to the latest version, we recommend you pull the latest tagged image. Pulling the image downloads the latest version to your computer.

#### [ Amazon ECR Public ]

```
$ docker pull public.ecr.aws/aws-cli/aws-cli:latest
```

#### [ Docker Hub ]

```
$ docker pull amazon/aws-cli:latest
```
