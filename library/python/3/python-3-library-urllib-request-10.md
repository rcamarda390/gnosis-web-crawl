---
title: "urllib.request — Extensible library for opening URLs: BaseHandler Objects"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: BaseHandler Objects."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-9.md
  - by-subject/python/3/python-3-library-urllib-request-11.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: BaseHandler Objects.

## BaseHandler Objects

BaseHandler objects provide a couple of methods that are directly useful, and others that are meant to be used by derived classes. These are intended for direct use:   BaseHandler.add_parent(director)

Add a director as parent.    BaseHandler.close()

Remove any parents.

The following attribute and methods should only be used by classes derived from BaseHandler.

Note

The convention has been adopted that subclasses defining <protocol>_request() or <protocol>_response() methods are named *Processor; all others are named *Handler.    BaseHandler.parent

A valid OpenerDirector, which can be used to open using a different protocol, or handle errors.    BaseHandler.default_open(req)

This method is not defined in BaseHandler, but subclasses should define it if they want to catch all URLs.

This method, if implemented, will be called by the parent OpenerDirector. It should return a file-like object as described in the return value of the open() method of OpenerDirector, or None. It should raise [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError), unless a truly exceptional thing happens (for example, [MemoryError](https://docs.python.org/3/builtins/exceptions.html#MemoryError) should not be mapped to URLError).

This method will be called before any protocol-specific open method.    BaseHandler.<protocol>_open(req)

This method is not defined in BaseHandler, but subclasses should define it if they want to handle URLs with the given protocol.

This method, if defined, will be called by the parent OpenerDirector. Return values should be the same as for default_open().    BaseHandler.unknown_open(req)

## BaseHandler Objects (cont. 1)

This method is not defined in BaseHandler, but subclasses should define it if they want to catch all URLs with no specific registered handler to open it.

This method, if implemented, will be called by the parent OpenerDirector. Return values should be the same as for default_open().    BaseHandler.http_error_default(req, fp, code, msg, hdrs)

This method is not defined in BaseHandler, but subclasses should override it if they intend to provide a catch-all for otherwise unhandled HTTP errors. It will be called automatically by the OpenerDirector getting the error, and should not normally be called in other circumstances.

OpenerDirector will call this method with five positional arguments:
1. a Request object,
1. a file-like object with the HTTP error body,
1. the three-digit code of the error, as an integer,
1. the user-visible explanation of the code, as a string, and
1. the headers of the error, as a mapping object.

Return values and exceptions raised should be the same as those of urlopen().    BaseHandler.http_error_<nnn>(req, fp, code, msg, hdrs)

nnn should be a three-digit HTTP error code. This method is also not defined in BaseHandler, but will be called, if it exists, on an instance of a subclass, when an HTTP error with code nnn occurs.

Subclasses should override this method to handle specific HTTP errors.

Arguments, return values and exceptions raised should be the same as for http_error_default().    BaseHandler.<protocol>_request(req)
