---
title: "urllib.request — Extensible library for opening URLs: OpenerDirector Objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: OpenerDirector Objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-8.md
  - by-subject/python/3/python-3-library-urllib-request-10.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: OpenerDirector Objects (cont. 1).

## OpenerDirector Objects (cont. 1)

Open the given url (which can be a request object or a string), optionally passing the given data. Arguments, return values and exceptions raised are the same as those of urlopen() (which simply calls the open() method on the currently installed global OpenerDirector). The optional timeout parameter specifies a timeout in seconds for blocking operations like the connection attempt (if not specified, the global default timeout setting will be used). The timeout feature actually works only for HTTP, HTTPS and FTP connections.    OpenerDirector.error(proto, *args)

Handle an error of the given protocol. This will call the registered error handlers for the given protocol with the given arguments (which are protocol specific). The HTTP protocol is a special case which uses the HTTP response code to determine the specific error handler; refer to the http_error_<type>() methods of the handler classes.

Return values and exceptions raised are the same as those of urlopen().

OpenerDirector objects open URLs in three stages:

The order in which these methods are called within each stage is determined by sorting the handler instances.
1. Every handler with a method named like <protocol>_request() has that method called to pre-process the request.
1. Handlers with a method named like <protocol>_open() are called to handle the request. This stage ends when a handler either returns a non-[None](https://docs.python.org/3/builtins/constants.html#None) value (ie. a response), or raises an exception (usually [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError)). Exceptions are allowed to propagate.

## OpenerDirector Objects (cont. 2)

In fact, the above algorithm is first tried for methods named default_open(). If all such methods return [None](https://docs.python.org/3/builtins/constants.html#None), the algorithm is repeated for methods named like <protocol>_open(). If all such methods return None, the algorithm is repeated for methods named unknown_open().

Note that the implementation of these methods may involve calls of the parent OpenerDirector instance’s open() and error() methods.
1. Every handler with a method named like <protocol>_response() has that method called to post-process the response.
