---
title: "urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 12"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 12."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-6.md
  - by-subject/python/3/python-3-library-urllib-request-8.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 12.

## urllib.request — Extensible library for opening URLs (continued 12)

Handle authentication with the proxy. password_mgr, if given, should be something that is compatible with HTTPPasswordMgr; refer to section HTTPPasswordMgr Objects for information on the interface that must be supported.    class urllib.request.HTTPHandler

A class to handle opening of HTTP URLs.    class urllib.request.HTTPSHandler(debuglevel=0, context=None, check_hostname=None)

A class to handle opening of HTTPS URLs. context and check_hostname have the same meaning as in [http.client.HTTPSConnection](https://docs.python.org/3/library/http.client.html#http.client.HTTPSConnection).

Changed in version 3.2: context and check_hostname were added.     class urllib.request.FileHandler

Open local files.    class urllib.request.DataHandler

Open data URLs.

Added in version 3.4.     class urllib.request.FTPHandler

Open FTP URLs.    class urllib.request.CacheFTPHandler

Open FTP URLs, keeping a cache of open FTP connections to minimize delays.    class urllib.request.UnknownHandler

A catch-all class to handle unknown URLs.    class urllib.request.HTTPErrorProcessor

Process HTTP error responses.

## Request Objects

The following methods describe Request’s public interface, and so all may be overridden in subclasses. It also defines several public attributes that can be used by clients to inspect the parsed request.   Request.full_url

The original URL passed to the constructor.

Changed in version 3.4.

Request.full_url is a property with setter, getter and a deleter. Getting full_url returns the original request URL with the fragment, if it was present.    Request.type

The URI scheme.    Request.host

The URI authority, typically a host, but may also contain a port separated by a colon.    Request.origin_req_host

The original host for the request, without port.    Request.selector

The URI path. If the Request uses a proxy, then selector will be the full URL that is passed to the proxy.    Request.data

The entity body for the request, or None if not specified.

Changed in version 3.4: Changing value of Request.data now deletes “Content-Length” header if it was previously set or calculated.     Request.unverifiable

boolean, indicates whether the request is unverifiable as defined by [RFC 2965](https://datatracker.ietf.org/doc/html/rfc2965.html).    Request.method

The HTTP request method to use. By default its value is [None](https://docs.python.org/3/builtins/constants.html#None), which means that get_method() will do its normal computation of the method to be used. Its value can be set (thus overriding the default computation in get_method()) either by providing a default value by setting it at the class level in a Request subclass, or by passing a value in to the Request constructor via the method argument.

Added in version 3.3.

Changed in version 3.4: A default value can now be set in subclasses; previously it could only be set via the constructor argument.     Request.get_method()
