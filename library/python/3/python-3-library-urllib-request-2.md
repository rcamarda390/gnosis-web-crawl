---
title: "urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 2)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-3.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: urllib.request — Extensible library for opening URLs (continued 2).

## urllib.request — Extensible library for opening URLs (continued 2)

In addition, if proxy settings are detected (for example, when a *_proxy environment variable like http_proxy is set), ProxyHandler is default installed and makes sure the requests are handled through the proxy.

The legacy urllib.urlopen function from Python 2.6 and earlier has been discontinued; urllib.request.urlopen() corresponds to the old urllib2.urlopen. Proxy handling, which was done by passing a dictionary parameter to urllib.urlopen, can be obtained by using ProxyHandler objects.

The default opener raises an [auditing event](by-subject/python/3/python-3-library-sys.md) urllib.Request with arguments fullurl, data, headers, method taken from the request object.

Changed in version 3.2: cafile and capath were added.

HTTPS virtual hosts are now supported if possible (that is, if [ssl.HAS_SNI](https://docs.python.org/3/library/ssl.html#ssl.HAS_SNI) is true).

data can be an iterable object.

Changed in version 3.3: cadefault was added.

Changed in version 3.4.3: context was added.

Changed in version 3.10: HTTPS connection now send an ALPN extension with protocol indicator http/1.1 when no context is given. Custom context should set ALPN protocols with [set_alpn_protocols()](https://docs.python.org/3/library/ssl.html#ssl.SSLContext.set_alpn_protocols).

Changed in version 3.13: Remove cafile, capath and cadefault parameters: use the context parameter instead.     urllib.request.install_opener(opener)

Install an OpenerDirector instance as the default global opener. Installing an opener is only necessary if you want urlopen to use that opener; otherwise, simply call OpenerDirector.open() instead of urlopen(). The code does not check for a real OpenerDirector, and any class with the appropriate interface will work.    urllib.request.build_opener([handler, ...])

## urllib.request — Extensible library for opening URLs (continued 3)

Return an OpenerDirector instance, which chains the handlers in the order given. handlers can be either instances of BaseHandler, or subclasses of BaseHandler (in which case it must be possible to call the constructor without any parameters). Instances of the following classes will be in front of the handlers, unless the handlers contain them, instances of them or subclasses of them: ProxyHandler (if proxy settings are detected), UnknownHandler, HTTPHandler, HTTPDefaultErrorHandler, HTTPRedirectHandler, FTPHandler, FileHandler, HTTPErrorProcessor.

If the Python installation has SSL support (i.e., if the [ssl](https://docs.python.org/3/library/ssl.html#module-ssl) module can be imported), HTTPSHandler will also be added.

A BaseHandler subclass may also change its handler_order attribute to modify its position in the handlers list.    urllib.request.pathname2url(path, *, add_scheme=False)

Convert the given local path to a file: URL. This function uses [quote()](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.quote) function to encode the path.

If add_scheme is false (the default), the return value omits the file: scheme prefix. Set add_scheme to true to return a complete URL.

This example shows the function being used on Windows:

```
>>> from urllib.request import pathname2url
>>> path = 'C:\\Program Files'
>>> pathname2url(path, add_scheme=True)
'file:///C:/Program%20Files'

```

Changed in version 3.14: Windows drive letters are no longer converted to uppercase, and : characters not following a drive letter no longer cause an [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) exception to be raised on Windows.
