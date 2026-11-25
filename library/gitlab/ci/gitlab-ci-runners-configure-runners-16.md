---
title: "Configuring runners: Configure fastzip to improve performance"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Configure fastzip to improve performance."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-15.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Configure fastzip to improve performance.

## Configure fastzip to improve performance

To tune fastzip, ensure the [FF_USE_FASTZIP](https://docs.gitlab.com/runner/configuration/feature-flags/#available-feature-flags) flag is enabled.
Then use any of the following environment variables.

| Variable                        | Description |
|---------------------------------|-------------|
| FASTZIP_ARCHIVER_CONCURRENCY  | The number of files to be concurrently compressed. Default is the number of CPUs available. |
| FASTZIP_ARCHIVER_BUFFER_SIZE  | The buffer size allocated per concurrency for each file. Data exceeding this number moves to scratch space. Default is 2 MiB. |
| FASTZIP_EXTRACTOR_CONCURRENCY | The number of files to be concurrently decompressed. Default is the number of CPUs available. |

Files in a zip archive are appended sequentially. This makes concurrent compression challenging. fastzip works around
this limitation by compressing files concurrently to disk first, and then copying the result back to zip archive
sequentially.

To avoid writing to disk and reading the contents back for smaller files, a small buffer per concurrency is used. This setting
can be controlled with FASTZIP_ARCHIVER_BUFFER_SIZE. The default size for this buffer is 2 MiB, therefore, a
concurrency of 16 allocates 32 MiB. Data that exceeds the buffer size is written to and read back from disk.
Therefore, using no buffer, FASTZIP_ARCHIVER_BUFFER_SIZE: 0, and only scratch space is a valid option.

FASTZIP_ARCHIVER_CONCURRENCY controls how many files are compressed concurrently. As previously mentioned, this setting
therefore can increase how much memory is being used. It can also increase the temporary data written to the scratch space.
The default is the number of CPUs available, but given the memory ramifications, this may not always be the best
setting.

## Configure fastzip to improve performance (cont. 1)

FASTZIP_EXTRACTOR_CONCURRENCY controls how many files are decompressed at once. Files from a zip archive can natively
be read concurrently, so no additional memory is allocated in addition to what the extractor requires. This
defaults to the number of CPUs available.
