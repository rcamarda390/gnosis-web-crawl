---
title: "CI/CD YAML syntax reference: cache (cont. 3)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: cache (cont. 3)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-22.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-24.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: cache (cont. 3).

## cache (cont. 3)

- The cache key is a SHA computed from the content of the listed files. If a file doesn't exist, it's ignored in the key calculation.
  If none of the specified files exist, the fallback key is default.
- Wildcard patterns like **/package.json can be used.
- A maximum of 10 files can be specified.

##### cache:key:files_commits

Use cache:key:files_commits to generate a new cache key when the latest commit changes
for the specified files. cache:key:files_commits cache keys change whenever
the specified files have a new commit, even if the file content remains identical.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- An array of up to two file paths or patterns.

Example of cache:key:files_commits:

```yaml
cache-job:
  script:
    - echo "This job uses a commit-based cache."
  cache:
    key:
      files_commits:
        - package.json
        - yarn.lock
    paths:
      - node_modules
```

This example creates a cache based on the commit history of package.json and yarn.lock.
If the commit history changes for these files, a new cache key is computed and a new cache is created.

Additional details:

- The cache key is a SHA computed from the most recent commit for each specified file.
- If a file doesn't exist, it's ignored in the key calculation.
- If none of the specified files exist, the fallback key is default.
- Cannot be used together with cache:key:files in the same cache configuration.

##### cache:key:prefix

Use cache:key:prefix to combine a prefix with the SHA computed for cache:key:files.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- A string.
- A predefined [CI/CD variable](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
- A combination of both.

Example of cache:key:prefix:

## cache (cont. 4)

```yaml
rspec:
  script:
    - echo "This rspec job uses a cache."
  cache:
    key:
      files:
        - Gemfile.lock
      prefix: $CI_JOB_NAME
    paths:
      - vendor/ruby
```

For example, adding a prefix of $CI_JOB_NAME causes the key to look like rspec-feef9576d21ee9b6a32e30c5c79d0a0ceb68d1e5.
If a branch changes Gemfile.lock, that branch has a new SHA checksum for cache:key:files.
A new cache key is generated, and a new cache is created for that key. If Gemfile.lock
is not found, the prefix is added to default, so the key in the example would be rspec-default.

Additional details:

- If no file in cache:key:files is changed in any commits, the prefix is added to the default key.

#### cache:untracked

Use untracked: true to cache all files that are untracked in your Git repository.
Untracked files include files that are:

- Ignored due to [.gitignore configuration](by-subject/git/general/git-gitignore.md).
- Created, but not added to the checkout with [git add](by-subject/git/general/git-git-add.md).

Caching untracked files can create unexpectedly large caches if the job downloads:

- Dependencies, like gems or node modules, which are usually untracked.
- Artifacts from a different job. Files extracted from the artifacts are untracked by default.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- true or false (default).

Example of cache:untracked:

```yaml
rspec:
  script: test
  cache:
    untracked: true
```

Additional details:

- You can combine cache:untracked with cache:paths to cache all untracked files and files in the configured paths.
  Use cache:paths to cache any specific files, including tracked files, or files that are outside of the working directory,
  and use cache: untracked to also cache all untracked files. For example:

  ```yaml
  rspec:
    script: test
    cache:
      untracked: true
      paths:
        - binaries/
  ```
