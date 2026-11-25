---
title: "urllib.request — Extensible library for opening URLs: BaseHandler Objects (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: BaseHandler Objects (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-10.md
  - by-subject/python/3/python-3-library-urllib-request-12.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: BaseHandler Objects (cont. 2).

## BaseHandler Objects (cont. 2)

This method is not defined in BaseHandler, but subclasses should define it if they want to pre-process requests of the given protocol.

This method, if defined, will be called by the parent OpenerDirector. req will be a Request object. The return value should be a Request object.    BaseHandler.<protocol>_response(req, response)

This method is not defined in BaseHandler, but subclasses should define it if they want to post-process responses of the given protocol.

This method, if defined, will be called by the parent OpenerDirector. req will be a Request object. response will be an object implementing the same interface as the return value of urlopen(). The return value should implement the same interface as the return value of urlopen().

## HTTPRedirectHandler Objects

Note

Some HTTP redirections require action from this module’s client code. If this is the case, [HTTPError](https://docs.python.org/3/library/urllib.error.html#urllib.error.HTTPError) is raised. See [RFC 2616](https://datatracker.ietf.org/doc/html/rfc2616.html) for details of the precise meanings of the various redirection codes.

An [HTTPError](https://docs.python.org/3/library/urllib.error.html#urllib.error.HTTPError) exception raised as a security consideration if the HTTPRedirectHandler is presented with a redirected URL which is not an HTTP, HTTPS or FTP URL.    HTTPRedirectHandler.redirect_request(req, fp, code, msg, hdrs, newurl)

Return a Request or None in response to a redirect. This is called by the default implementations of the http_error_30*() methods when a redirection is received from the server. If a redirection should take place, return a new Request to allow http_error_30*() to perform the redirect to newurl. Otherwise, raise [HTTPError](https://docs.python.org/3/library/urllib.error.html#urllib.error.HTTPError) if no other handler should try to handle this URL, or return None if you can’t but another handler might.

Note

The default implementation of this method does not strictly follow [RFC 2616](https://datatracker.ietf.org/doc/html/rfc2616.html), which says that 301 and 302 responses to POST requests must not be automatically redirected without confirmation by the user. In reality, browsers do allow automatic redirection of these responses, changing the POST to a GET, and the default implementation reproduces this behavior.     HTTPRedirectHandler.http_error_301(req, fp, code, msg, hdrs)

Redirect to the Location: or URI: URL. This method is called by the parent OpenerDirector when getting an HTTP ‘moved permanently’ response.    HTTPRedirectHandler.http_error_302(req, fp, code, msg, hdrs)

The same as http_error_301(), but called for the ‘found’ response.    HTTPRedirectHandler.http_error_303(req, fp, code, msg, hdrs)

## HTTPRedirectHandler Objects (cont. 1)

The same as http_error_301(), but called for the ‘see other’ response.    HTTPRedirectHandler.http_error_307(req, fp, code, msg, hdrs)

The same as http_error_301(), but called for the ‘temporary redirect’ response. It does not allow changing the request method from POST to GET.    HTTPRedirectHandler.http_error_308(req, fp, code, msg, hdrs)

The same as http_error_301(), but called for the ‘permanent redirect’ response. It does not allow changing the request method from POST to GET.

Added in version 3.11.

## HTTPCookieProcessor Objects

HTTPCookieProcessor instances have one attribute:   HTTPCookieProcessor.cookiejar

The [http.cookiejar.CookieJar](https://docs.python.org/3/library/http.cookiejar.html#http.cookiejar.CookieJar) in which cookies are stored.
