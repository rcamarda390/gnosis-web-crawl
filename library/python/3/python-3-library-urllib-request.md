---
title: "urllib.request — Extensible library for opening URLs"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request-2.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs.

Source code: [Lib/urllib/request.py](https://github.com/python/cpython/tree/3.15/Lib/urllib/request.py)

The urllib.request module defines functions and classes which help in opening URLs (mostly HTTP) in a complex world — basic and digest authentication, redirections, cookies and more.

See also

The [Requests package](https://requests.readthedocs.io/en/master/) is recommended for a higher-level HTTP client interface.

Warning

On macOS it is unsafe to use this module in programs using [os.fork()](by-subject/python/3/python-3-library-os.md) because the getproxies() implementation for macOS uses a higher-level system API. Set the environment variable no_proxy to * to avoid this problem (e.g. os.environ["no_proxy"] = "*").

[Availability](https://docs.python.org/3/library/intro.html#availability): not WASI.

This module does not work or is not available on WebAssembly. See [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

The urllib.request module defines the following functions:   urllib.request.urlopen(url, data=None, [timeout, ]*, context=None)

Open url, which can be either a string containing a valid, properly encoded URL, or a Request object.

data must be an object specifying additional data to be sent to the server, or None if no such data is needed. See Request for details.

urllib.request module uses HTTP/1.1 and includes Connection:close header in its HTTP requests.

The optional timeout parameter specifies a timeout in seconds for blocking operations like the connection attempt (if not specified, the global default timeout setting will be used). This actually only works for HTTP, HTTPS and FTP connections.

If context is specified, it must be a [ssl.SSLContext](https://docs.python.org/3/library/ssl.html#ssl.SSLContext) instance describing the various SSL options. See [HTTPSConnection](https://docs.python.org/3/library/http.client.html#http.client.HTTPSConnection) for more details.

## urllib.request — Extensible library for opening URLs (continued 1)

This function always returns an object which can work as a [context manager](https://docs.python.org/3/glossary.html#term-context-manager) and has the properties url, headers, and status. See urllib.response.addinfourl for more detail on these properties.

For HTTP and HTTPS URLs, this function returns a [http.client.HTTPResponse](https://docs.python.org/3/library/http.client.html#http.client.HTTPResponse) object slightly modified. In addition to the three new methods above, the msg attribute contains the same information as the [reason](https://docs.python.org/3/library/http.client.html#http.client.HTTPResponse.reason) attribute — the reason phrase returned by server — instead of the response headers as it is specified in the documentation for HTTPResponse.

For FTP, file, and data URLs, this function returns a urllib.response.addinfourl object.

Raises [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError) on protocol errors.

Exceptions raised while reading or parsing an HTTP response are not wrapped in [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError) and propagate unchanged. These include subclasses of [http.client.HTTPException](https://docs.python.org/3/library/http.client.html#http.client.HTTPException), such as [BadStatusLine](https://docs.python.org/3/library/http.client.html#http.client.BadStatusLine) for a malformed status line, and subclasses of [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError), such as [TimeoutError](https://docs.python.org/3/builtins/exceptions.html#TimeoutError) if the server does not respond within timeout seconds, or [RemoteDisconnected](https://docs.python.org/3/library/http.client.html#http.client.RemoteDisconnected) if the server closes the connection without sending a response. [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised if url is not a valid URL.

Note that None may be returned if no handler handles the request (though the default installed global OpenerDirector uses UnknownHandler to ensure this never happens).
