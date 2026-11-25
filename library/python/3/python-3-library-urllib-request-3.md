---
title: "urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 4)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-2.md
  - by-subject/python/3/python-3-library-urllib-request-4.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 4).

## urllib.request — Extensible library for opening URLs (continued 4)

Changed in version 3.14: Paths beginning with a slash are converted to URLs with authority sections. For example, the path /etc/hosts is converted to the URL ///etc/hosts.

Changed in version 3.14: The add_scheme parameter was added.     urllib.request.url2pathname(url, *, require_scheme=False, resolve_host=False)

Convert the given file: URL to a local path. This function uses [unquote()](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.unquote) to decode the URL.

If require_scheme is false (the default), the given value should omit a file: scheme prefix. If require_scheme is set to true, the given value should include the prefix; a [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError) is raised if it doesn’t.

The URL authority is discarded if it is empty, localhost, or the local hostname. Otherwise, if resolve_host is set to true, the authority is resolved using [socket.gethostbyname()](https://docs.python.org/3/library/socket.html#socket.gethostbyname) and discarded if it matches a local IP address (as per [RFC 8089 §3](https://datatracker.ietf.org/doc/html/rfc8089.html#section-3)). If the authority is still unhandled, then on Windows a UNC path is returned, and on other platforms a [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError) is raised.

This example shows the function being used on Windows:

```
>>> from urllib.request import url2pathname
>>> url = 'file:///C:/Program%20Files'
>>> url2pathname(url, require_scheme=True)
'C:\\Program Files'

```

Changed in version 3.14: Windows drive letters are no longer converted to uppercase, and : characters not following a drive letter no longer cause an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exception to be raised on Windows.

Changed in version 3.14: The URL authority is discarded if it matches the local hostname. Otherwise, if the authority isn’t empty or localhost, then on Windows a UNC path is returned (as before), and on other platforms a [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError) is raised.

## urllib.request — Extensible library for opening URLs (continued 5)

Changed in version 3.14: The URL query and fragment components are discarded if present.

Changed in version 3.14: The require_scheme and resolve_host parameters were added.     urllib.request.getproxies()

This helper function returns a dictionary of scheme to proxy server URL mappings. It scans the environment for variables named <scheme>_proxy, in a case insensitive approach, for all operating systems first, and when it cannot find it, looks for proxy information from System Configuration for macOS and Windows Systems Registry for Windows. If both lowercase and uppercase environment variables exist (and disagree), lowercase is preferred.

Note

If the environment variable REQUEST_METHOD is set, which usually indicates your script is running in a CGI environment, the environment variable HTTP_PROXY (uppercase _PROXY) will be ignored. This is because that variable can be injected by a client using the “Proxy:” HTTP header. If you need to use an HTTP proxy in a CGI environment, either use ProxyHandler explicitly, or make sure the variable name is in lowercase (or at least the _proxy suffix).

The following classes are provided:   class urllib.request.Request(url, data=None, headers={}, origin_req_host=None, unverifiable=False, method=None)

This class is an abstraction of a URL request.

url should be a string containing a valid, properly encoded URL.
