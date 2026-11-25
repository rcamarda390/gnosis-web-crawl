---
title: "git git-config: Variables (cont. 86)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 86)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-54.md
  - by-subject/git/general/git-git-config-56.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 86).

## Variables (cont. 86)

How many HTTP requests to launch in parallel. Can be overridden by the GIT_HTTP_MAX_REQUESTS environment variable. Default is 5.  http.minSessions

The number of curl sessions (counted across slots) to be kept across requests. They will not be ended with curl_easy_cleanup() until http_cleanup() is invoked. If USE_CURL_MULTI is not defined, this value will be capped at 1. Defaults to 1.  http.postBuffer

Maximum size in bytes of the buffer used by smart HTTP transports when POSTing data to the remote system. For requests larger than this buffer size, HTTP/1.1 and Transfer-Encoding: chunked is used to avoid creating a massive pack file locally. Default is 1 MiB, which is sufficient for most requests.

Note that raising this limit is only effective for disabling chunked transfer encoding and therefore should be used only where the remote server or a proxy only supports HTTP/1.0 or is noncompliant with the HTTP standard. Raising this is not, in general, an effective solution for most push problems, but can increase memory consumption significantly since the entire buffer is allocated even for small pushes.   http.lowSpeedLimit  http.lowSpeedTime

If the HTTP transfer speed, in bytes per second, is less than http.lowSpeedLimit for longer than http.lowSpeedTime seconds, the transfer is aborted. Can be overridden by the GIT_HTTP_LOW_SPEED_LIMIT and GIT_HTTP_LOW_SPEED_TIME environment variables.  http.keepAliveIdle

Specifies how long in seconds to wait on an idle connection before sending TCP keepalive probes (if supported by the OS). If unset, curl’s default value is used. Can be overridden by the GIT_HTTP_KEEPALIVE_IDLE environment variable.  http.keepAliveInterval

Specifies how long in seconds to wait between TCP keepalive probes (if supported by the OS). If unset, curl’s default value is used. Can be overridden by the GIT_HTTP_KEEPALIVE_INTERVAL environment variable.  http.keepAliveCount

## Variables (cont. 87)

Specifies how many TCP keepalive probes to send before giving up and terminating the connection (if supported by the OS). If unset, curl’s default value is used. Can be overridden by the GIT_HTTP_KEEPALIVE_COUNT environment variable.  http.retryAfter

Default wait time in seconds before retrying when a server returns HTTP 429 (Too Many Requests) without a Retry-After header. Defaults to 0 (retry immediately). When a Retry-After header is present, its value takes precedence over this setting; however, automatic use of the server-provided Retry-After header requires libcurl 7.66.0 or later. On older versions, configure this setting manually to control the retry delay. Can be overridden by the GIT_HTTP_RETRY_AFTER environment variable. See also http.maxRetries and http.maxRetryTime.  http.maxRetries

Maximum number of times to retry after receiving HTTP 429 (Too Many Requests) responses. Set to 0 (the default) to disable retries. Can be overridden by the GIT_HTTP_MAX_RETRIES environment variable. See also http.retryAfter and http.maxRetryTime.  http.maxRetryTime

Maximum time in seconds to wait for a single retry attempt when handling HTTP 429 (Too Many Requests) responses. If the server requests a delay (via Retry-After header) or if http.retryAfter is configured with a value that exceeds this maximum, Git will fail immediately rather than waiting. Default is 300 seconds (5 minutes). Can be overridden by the GIT_HTTP_MAX_RETRY_TIME environment variable. See also http.retryAfter and http.maxRetries.  http.noEPSV

A boolean which disables using of EPSV ftp command by curl. This can be helpful with some "poor" ftp servers which don’t support EPSV mode. Can be overridden by the GIT_CURL_FTP_NO_EPSV environment variable. Default is false (curl will use EPSV).  http.userAgent
