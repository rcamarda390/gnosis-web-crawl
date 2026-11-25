---
title: "urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 8)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 8)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-4.md
  - by-subject/python/3/python-3-library-urllib-request-6.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 8).

## urllib.request — Extensible library for opening URLs (continued 8)

Changed in version 3.6: Do not raise an error if the Content-Length has not been provided and data is neither None nor a bytes object. Fall back to use chunked transfer encoding instead.     class urllib.request.OpenerDirector

The OpenerDirector class opens URLs via BaseHandlers chained together. It manages the chaining of handlers, and recovery from errors.    class urllib.request.BaseHandler

This is the base class for all registered handlers — and handles only the simple mechanics of registration.    class urllib.request.HTTPDefaultErrorHandler

A class which defines a default handler for HTTP error responses; all responses are turned into [HTTPError](https://docs.python.org/3/library/urllib.error.html#urllib.error.HTTPError) exceptions.    class urllib.request.HTTPRedirectHandler

A class to handle redirections.    class urllib.request.HTTPCookieProcessor(cookiejar=None)

A class to handle HTTP Cookies.    class urllib.request.ProxyHandler(proxies=None)

Cause requests to go through a proxy. If proxies is given, it must be a dictionary mapping protocol names to URLs of proxies. The default is to read the list of proxies from the environment variables <protocol>_proxy. If no proxy environment variables are set, then in a Windows environment proxy settings are obtained from the registry’s Internet Settings section, and in a macOS environment proxy information is retrieved from the System Configuration Framework.

To disable autodetected proxy pass an empty dictionary.

The no_proxy environment variable can be used to specify hosts which shouldn’t be reached via proxy; if set, it should be a comma-separated list of hostname suffixes, optionally with :port appended, for example cern.ch,ncsa.uiuc.edu,some.host:8080.

Note

HTTP_PROXY will be ignored if a variable REQUEST_METHOD is set; see the documentation on getproxies().

## urllib.request — Extensible library for opening URLs (continued 9)

Because proxies holds at most one proxy for each protocol, it cannot use a proxy auto-config (PAC) file, which selects a proxy for each URL. See this example for one way to use a PAC file.    class urllib.request.HTTPPasswordMgr

Keep a database of (realm, uri) -> (user, password) mappings.    class urllib.request.HTTPPasswordMgrWithDefaultRealm

Keep a database of (realm, uri) -> (user, password) mappings. A realm of None is considered a catch-all realm, which is searched if no other realm fits.    class urllib.request.HTTPPasswordMgrWithPriorAuth

A variant of HTTPPasswordMgrWithDefaultRealm that also has a database of uri -> is_authenticated mappings. Can be used by a BasicAuth handler to determine when to send authentication credentials immediately instead of waiting for a 401 response first.

Added in version 3.5.     class urllib.request.AbstractBasicAuthHandler(password_mgr=None)
