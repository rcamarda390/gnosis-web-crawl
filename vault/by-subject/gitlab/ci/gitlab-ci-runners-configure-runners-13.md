---
title: "Configuring runners: Tune TCP settings for high-latency connections"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Configuring runners: Tune TCP settings for high-latency connections."
relates_to: ["gitlab-ci-runners-configure-runners", "gitlab-ci-runners-configure-runners-12", "gitlab-ci-runners-configure-runners-14"]
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Configuring runners: Tune TCP settings for high-latency connections.

## Tune TCP settings for high-latency connections

If significant network latency exists between the runner and the GitLab instance,
the default TCP window size might limit throughput. On the runner host,
increase the TCP window size to allow more data in flight.

For example, on Linux, increase the maximum TCP buffer sizes:

```shell
sudo sysctl -w net.core.rmem_max=16777216
sudo sysctl -w net.core.wmem_max=16777216
sudo sysctl -w net.ipv4.tcp_rmem="4096 87380 16777216"
sudo sysctl -w net.ipv4.tcp_wmem="4096 65536 16777216"
```

To make these changes persistent across reboots, add them to `/etc/sysctl.conf`.

> [!note]
> TCP tuning is a host-level change that affects all network connections on the
> runner machine. Test changes in a non-production environment first.

## Artifact provenance metadata

Runners can generate an [SLSA Provenance](https://slsa.dev/spec/v1.0/provenance)
and produce an [SLSA Statement](https://slsa.dev/spec/v1.0/attestation-model#model-and-terminology)
that binds the provenance to all build artifacts.
The statement is called artifact provenance metadata.

To enable artifact provenance metadata, set the `RUNNER_GENERATE_ARTIFACTS_METADATA` environment
variable to `true`. You can set the variable globally or for individual jobs:

```yaml
variables:
  RUNNER_GENERATE_ARTIFACTS_METADATA: "true"

job1:
  variables:
    RUNNER_GENERATE_ARTIFACTS_METADATA: "true"
```

The metadata renders in a plain text `.json` file stored with the artifact. The
filename is `{ARTIFACT_NAME}-metadata.json`. `ARTIFACT_NAME` is the
[name for the artifact](../jobs/job_artifacts.md#with-an-explicitly-defined-artifact-name)
defined in the `.gitlab-ci.yml` file. If the name is not defined, the default filename is
`artifacts-metadata.json`.

## Provenance metadata format

The artifact provenance metadata is generated in the
[in-toto v0.1 Statement](https://github.com/in-toto/attestation/tree/v0.1.0/spec#statement) format.
It contains a provenance predicate generated in the [SLSA 1.0 Provenance](https://slsa.dev/spec/v1.0/provenance) format.

These fields are populated by default:

## Provenance metadata format (cont. 1)

| Field                                                             | Value |
|-------------------------------------------------------------------|-------|
| `_type`                                                           | `https://in-toto.io/Statement/v0.1` |
| `subject`                                                         | Set of software artifacts the metadata applies to |
| `subject[].name`                                                  | The filename of the artifact. |
| `subject[].sha256`                                                | The artifact's `sha256` checksum. |
| `predicateType`                                                   | `https://slsa.dev/provenance/v1` |
| `predicate.buildDefinition.buildType`                             | `https://gitlab.com/gitlab-org/gitlab-runner/-/blob/{GITLAB_RUNNER_VERSION}/PROVENANCE.md`. For example, v19.0.0 |
| `predicate.runDetails.builder.id`                                 | A URI pointing to the runner details page, for example, `https://gitlab.com/gitlab-com/www-gitlab-com/-/runners/3785264`. |
| `predicate.buildDefinition.externalParameters`                    | The names of any CI/CD or environment variables available during the build command execution. The value is always represented as an empty string to protect secrets. |
| `predicate.buildDefinition.externalParameters.source`             | The URL of the project. |
| `predicate.buildDefinition.externalParameters.entryPoint`         | The name of the CI/CD job that triggered the build. |
| `predicate.buildDefinition.internalParameters.name`               | The name of the runner. |
| `predicate.buildDefinition.internalParameters.executor`           | The runner executor. |
| `predicate.buildDefinition.internalParameters.architecture`       | The architecture on which the CI/CD job is run. |
| `predicate.buildDefinition.internalParameters.job`                | The ID of the CI/CD job that triggered the build. |
