---
title: "Configuring runners: System calls not available on GitLab.com instance runners"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: System calls not available on GitLab.com instance runners."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-12.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-14.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: System calls not available on GitLab.com instance runners.

## System calls not available on GitLab.com instance runners

GitLab.com instance runners run on CoreOS. This means that you cannot use some system calls, like getlogin, from the C standard library.

## Artifact and cache settings

Artifact and cache settings control the compression ratio of artifacts and caches.
Use these settings to specify the size of the archive produced by a job.

- On a slow network, uploads might be faster for smaller archives.
- On a fast network where bandwidth and storage are not a concern, uploads might be faster using the fastest compression ratio, despite the archive produced being larger.

For [GitLab Pages](by-subject/gitlab/user/gitlab-user-project-pages.md) to serve
[HTTP Range requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests), artifacts
should use the ARTIFACT_COMPRESSION_LEVEL: fastest setting, as only uncompressed zip archives
support this feature.

A meter can be enabled to provide the rate of transfer for uploads and downloads.

You can set a maximum time for cache upload and download with the CACHE_REQUEST_TIMEOUT setting.
Use this setting when slow cache uploads substantially increase the duration of your job.

```yaml
variables:
  # output upload and download progress every 2 seconds
  TRANSFER_METER_FREQUENCY: "2s"

  # Use fast compression for artifacts, resulting in larger archives
  ARTIFACT_COMPRESSION_LEVEL: "fast"

  # Use no compression for caches
  CACHE_COMPRESSION_LEVEL: "fastest"

  # Set maximum duration of cache upload and download
  CACHE_REQUEST_TIMEOUT: 5
```

## Artifact and cache settings (cont. 1)

| Variable                     | Description |
|------------------------------|-------------|
| TRANSFER_METER_FREQUENCY   | Specify how often to print the meter's transfer rate. It can be set to a duration (for example, 1s or 1m30s). A duration of 0 disables the meter (default). When a value is set, the pipeline shows a progress meter for artifact and cache uploads and downloads. |
| ARTIFACT_COMPRESSION_LEVEL | To adjust compression ratio, set to fastest, fast, default, slow, or slowest. This setting works with the Fastzip archiver only, so the GitLab Runner feature flag [FF_USE_FASTZIP](https://docs.gitlab.com/runner/configuration/feature-flags/#available-feature-flags) must also be enabled. |
| ARTIFACT_DIRECT_DOWNLOAD   | Set to false to download artifacts through GitLab, instead of asking GitLab to redirect the download to object storage. Default is true. If the runner's config.toml sets [direct_download](https://docs.gitlab.com/runner/configuration/advanced-configuration/#the-runnersartifact-section), or the deprecated FF_USE_DIRECT_DOWNLOAD feature flag in [runners.feature_flags], that value takes precedence. Requires GitLab Runner 19.6 or later. |
| CACHE_COMPRESSION_LEVEL    | To adjust compression ratio, set to fastest, fast, default, slow, or slowest. This setting works with the Fastzip archiver only, so the GitLab Runner feature flag [FF_USE_FASTZIP](https://docs.gitlab.com/runner/configuration/feature-flags/#available-feature-flags) must also be enabled. |
| CACHE_REQUEST_TIMEOUT      | Configure the maximum duration of cache upload and download operations for a single job in minutes. Default is 10 minutes. |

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

To make these changes persistent across reboots, add them to /etc/sysctl.conf.

> [!note]
> TCP tuning is a host-level change that affects all network connections on the
> runner machine. Test changes in a non-production environment first.
