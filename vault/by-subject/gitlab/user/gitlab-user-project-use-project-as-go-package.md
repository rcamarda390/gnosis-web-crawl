---
title: "Use a project as a Go package"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/use_project_as_go_package
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Use a project as a Go package."
relates_to: ["gitlab-user-project-use-project-as-go-package-2"]
---

# Use a project as a Go package

> Source: https://docs.gitlab.com/user/project/use_project_as_go_package · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Use a project as a Go package.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- Changed in [GitLab 17.3](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/161162) to return 404 errors for unauthorized `go get` requests.
- Changed in [GitLab 19.4](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/250766) to support fine-grained personal access tokens.

{{< /history >}}

Prerequisites:

- To use a private project in a subgroup as a Go package, you must [authenticate Go requests](#authenticate-go-requests-to-private-projects). Go requests that are not authenticated cause
  `go get` to fail. You don't need to authenticate Go requests for projects that are not in subgroups.

To use a project as a Go package, use the `go get` and `godoc.org` discovery requests. You can use the meta tags:

- [`go-import`](https://pkg.go.dev/cmd/go#hdr-Remote_import_paths)
- [`go-source`](https://github.com/golang/gddo/wiki/Source-Code-Links)

> [!note]
> If you make a `go get` request with invalid HTTP credentials, you receive a 404 error.
> You can find the HTTP credentials in `~/.netrc` (MacOS and Linux) or `~/_netrc` (Windows).
> In Go 1.24 and later, you can also use the `GOAUTH` environment variable to provide credentials.
> For more information, see [authenticate with `GOAUTH`](#authenticate-with-goauth).

## Authenticate Go requests to private projects

Prerequisites:

- Your GitLab instance must be accessible with HTTPS.
- You must have one of the following:
  - A [personal access token](../profile/personal_access_tokens.md) with `read_api` scope.
  - A [fine-grained personal access token](../../auth/tokens/fine_grained_access_tokens.md) with the
    Download permission for the Code resource, scoped to the project.

## Authenticate with `GOAUTH`

In Go 1.24 and later, use the
[`GOAUTH` environment variable](https://pkg.go.dev/cmd/go@master#hdr-GOAUTH_environment_variable)
to provide credentials with a custom command.

> [!note]
> The `git dir` value for `GOAUTH` does not work for private projects in nested subgroups
> with a depth greater than 1. Use a custom command instead.

To authenticate with `GOAUTH`, create a custom command that adds an HTTP Basic
authentication header to Go requests. The following example uses your Git over HTTPS
credentials, returned by `git credential fill`, to authenticate requests to `gitlab.com`:

```shell
#!/usr/bin/env bash
GITLAB_URL="https://gitlab.com"

creds=$(echo "url=${GITLAB_URL}" | git credential fill 2>&1) || {
  printf >&2 'error: git credential fill failed:\n%s\n' "$creds"
  exit 1
}

username=""
password=""
while IFS='=' read -r key value; do
  case "$key" in
    username) username="$value" ;;
    password) password="$value" ;;
  esac
done <<< "$creds"

if [ -z "$username" ] || [ -z "$password" ]; then
  printf >&2 'error: git credential fill did not return a username or password for %s\n' "$GITLAB_URL"
  exit 1
fi

encoded=$(printf '%s:%s' "$username" "$password" | base64 | tr -d '\n')

# Expected output format: https://pkg.go.dev/cmd/go@master#hdr-GOAUTH_environment_variable
printf '%s\n\nAuthorization: Basic %s\n\n' "$GITLAB_URL" "$encoded"
```

To use this script:

1. Save the script to a file, for example `gitlab_goauth.sh`.
1. Make the file executable:

   ```shell
   chmod +x gitlab_goauth.sh
   ```

1. Set the `GOAUTH` environment variable to the absolute path of your command:

   ```shell
   export GOAUTH="<absolute_path_to_your_command>"
   ```

Alternatively, to use your existing `.netrc` file with `GOAUTH`:

```shell
export GOAUTH="netrc"
```

## Authenticate with `.netrc`

To authenticate Go requests with a
[`.netrc`](https://everything.curl.dev/usingcurl/netrc.html) file,
create the file with the following information:

```plaintext
machine gitlab.example.com
login <gitlab_user_name>
password <personal_access_token>
```

On Windows, Go reads `~/_netrc` instead of `~/.netrc`.

The `go` command does not transmit credentials over insecure connections. It authenticates
HTTPS requests made by Go, but does not authenticate requests made
through Git.
