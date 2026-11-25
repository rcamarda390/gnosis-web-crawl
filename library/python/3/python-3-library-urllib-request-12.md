---
title: "urllib.request — Extensible library for opening URLs: ProxyHandler Objects   ProxyHandler.<protocol>_open(request)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: ProxyHandler Objects   ProxyHandler.<protocol>_open(request)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-11.md
  - by-subject/python/3/python-3-library-urllib-request-13.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: ProxyHandler Objects   ProxyHandler.<protocol>_open(request).

## ProxyHandler Objects   ProxyHandler.<protocol>_open(request)

The ProxyHandler will have a method <protocol>_open() for every protocol which has a proxy in the proxies dictionary given in the constructor. The method will modify requests to go through the proxy, by calling request.set_proxy(), and call the next handler in the chain to actually execute the protocol.

## HTTPPasswordMgr Objects

These methods are available on HTTPPasswordMgr and HTTPPasswordMgrWithDefaultRealm objects.   HTTPPasswordMgr.add_password(realm, uri, user, passwd)

uri can be either a single URI, or a sequence of URIs. realm, user and passwd must be strings. The credentials for realm apply to any registered URI and to paths below it. If a URI includes a scheme, its credentials only match authentication URIs with the same scheme or no scheme. A URI without a scheme matches authentication URIs with any scheme.

Changed in version 3.15: Authentication credentials for URIs with a scheme are now scoped by that scheme.     HTTPPasswordMgr.find_user_password(realm, authuri)

Get user/password for given realm and URI, if any. This method will return (None, None) if there is no matching user/password.

For HTTPPasswordMgrWithDefaultRealm objects, the realm None will be searched if the given realm has no matching user/password.

## HTTPPasswordMgrWithPriorAuth Objects

This password manager extends HTTPPasswordMgrWithDefaultRealm to support tracking URIs for which authentication credentials should always be sent.   HTTPPasswordMgrWithPriorAuth.add_password(realm, uri, user, passwd, is_authenticated=False)

realm, uri, user, passwd are as for HTTPPasswordMgr.add_password(). is_authenticated sets the initial value of the is_authenticated flag for the given URI or list of URIs. If is_authenticated is specified as True, realm is ignored.    HTTPPasswordMgrWithPriorAuth.find_user_password(realm, authuri)

Same as for HTTPPasswordMgrWithDefaultRealm objects    HTTPPasswordMgrWithPriorAuth.update_authenticated(self, uri, is_authenticated=False)

Update the is_authenticated flag for the given uri or list of URIs.    HTTPPasswordMgrWithPriorAuth.is_authenticated(self, authuri)

Returns the current state of the is_authenticated flag for the given URI.

## AbstractBasicAuthHandler Objects   AbstractBasicAuthHandler.http_error_auth_reqed(authreq, host, req, headers)

Handle an authentication request by getting a user/password pair, and re-trying the request. authreq should be the name of the header where the information about the realm is included in the request, host specifies the URL and path to authenticate for, req should be the (failed) Request object, and headers should be the error headers.

headers must be a mapping-like object with case-insensitive lookup that implements the get_all() method, such as [email.message.Message](https://docs.python.org/3/library/email.compat32-message.html#email.message.Message) or [wsgiref.headers.Headers](https://docs.python.org/3/library/wsgiref.html#wsgiref.headers.Headers).

host is either an authority (e.g. "python.org") or a URL containing an authority component (e.g. "https://python.org/"). In either case, the authority must not contain a userinfo component (so, "python.org" and "python.org:80" are fine, "joe:password@python.org" is not).

## HTTPBasicAuthHandler Objects   HTTPBasicAuthHandler.http_error_401(req, fp, code, msg, hdrs)

Retry the request with authentication information, if available.

## ProxyBasicAuthHandler Objects   ProxyBasicAuthHandler.http_error_407(req, fp, code, msg, hdrs)

Retry the request with authentication information, if available.
