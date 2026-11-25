---
title: "CI/CD YAML syntax reference: id_tokens"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: id_tokens."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-31.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-33.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: id_tokens.

## id_tokens

- target_audience [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/639815) in GitLab 19.7.

Use id_tokens to create [ID tokens](https://docs.gitlab.com/secrets/id_token_authentication.md) to authenticate with third party services. All
JWTs created this way support OIDC authentication. The required aud sub-keyword is used to configure the aud claim for the JWT.

Use the optional target_audience sub-keyword to exchange the ID token for a credential
for another service with the token exchange API.
The target_audience claim names the service the credential is for.

Job configuration and default configuration does not merge together.
If the pipeline has default:id_tokens defined, and the job also has id_tokens,
the job configuration takes precedence and the default configuration is not used.

Supported values:

- Token names with their aud claims. aud supports:
  - A single string.
  - An array of strings.
  - [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
- Optional. target_audience: A single string of 1 to 255 characters. CI/CD variables are not supported.
  When you set target_audience, aud must be only the token exchange URL, $CI_SERVER_URL/api/v4/token_exchange. Otherwise, the job fails.

Example of id_tokens:

```yaml
job_with_id_tokens:
  id_tokens:
    ID_TOKEN_1:
      aud: https://vault.example.com
    ID_TOKEN_2:
      aud:
        - https://gcp.com
        - https://aws.com
    SIGSTORE_ID_TOKEN:
      aud: sigstore
    EXCHANGE_ID_TOKEN:
      aud: $CI_SERVER_URL/api/v4/token_exchange
      target_audience: gitlab-artifact-registry
  script:
    - command_to_authenticate_with_vault $ID_TOKEN_1
    - command_to_authenticate_with_aws $ID_TOKEN_2
    - command_to_authenticate_with_gcp $ID_TOKEN_2
```

Related topics:

- [ID token authentication](https://docs.gitlab.com/secrets/id_token_authentication.md).
- [Connect to cloud services](https://docs.gitlab.com/cloud_services/_index.md).
- [Keyless signing with Sigstore](https://docs.gitlab.com/ci/signing_examples.md).

## image

Use image to specify a Docker image that the job runs in.

Job configuration and default configuration does not merge together.
If the pipeline has default:image defined, and the job also has image,
the job configuration takes precedence and the default configuration is not used.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values: The name of the image, including the registry path if needed, in one of these formats:

- <image-name> (Same as using <image-name> with the latest tag)
- <image-name>:<tag>
- <image-name>@<digest>

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of image:

```yaml
default:
  image: ruby:3.0

rspec:
  script: bundle exec rspec

rspec 2.7:
  image: registry.example.com/my-group/my-project/ruby:2.7
  script: bundle exec rspec
```

In this example, the ruby:3.0 image is the default for all jobs in the pipeline.
The rspec 2.7 job does not use the default, because it overrides the default with
a job-specific image section.

Additional details:

- Using image at the top level, but not in the default section, is [deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#globally-defined-image-services-cache-before_script-after_script).

Related topics:

- [Run your CI/CD jobs in Docker containers](https://docs.gitlab.com/docker/using_docker_images.md).

#### image:name

The name of the Docker image that the job runs in. Similar to image used by itself.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values: The name of the image, including the registry path if needed, in one of these formats:

- <image-name> (Same as using <image-name> with the latest tag)
- <image-name>:<tag>
- <image-name>@<digest>

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of image:name:
