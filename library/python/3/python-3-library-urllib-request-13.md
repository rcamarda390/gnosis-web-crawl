---
title: "urllib.request — Extensible library for opening URLs: AbstractDigestAuthHandler Objects   AbstractDigestAuthHandler.http"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: AbstractDigestAuthHandler Objects   AbstractDigestAuthHandler.http."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-12.md
  - by-subject/python/3/python-3-library-urllib-request-14.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: AbstractDigestAuthHandler Objects   AbstractDigestAuthHandler.http.

## AbstractDigestAuthHandler Objects   AbstractDigestAuthHandler.http_error_auth_reqed(authreq, host, req, headers)

authreq should be the name of the header where the information about the realm is included in the request, host should be the host to authenticate to, req should be the (failed) Request object, and headers should be the error headers.

headers must be a mapping-like object with case-insensitive lookup, such as [email.message.Message](https://docs.python.org/3/library/email.compat32-message.html#email.message.Message) or [wsgiref.headers.Headers](https://docs.python.org/3/library/wsgiref.html#wsgiref.headers.Headers).

## HTTPDigestAuthHandler Objects   HTTPDigestAuthHandler.http_error_401(req, fp, code, msg, hdrs)

Retry the request with authentication information, if available.

## ProxyDigestAuthHandler Objects   ProxyDigestAuthHandler.http_error_407(req, fp, code, msg, hdrs)

Retry the request with authentication information, if available.

## HTTPHandler Objects   HTTPHandler.http_open(req)

Send an HTTP request, which can be either GET or POST, depending on req.data.

## HTTPSHandler Objects   HTTPSHandler.https_open(req)

Send an HTTPS request, which can be either GET or POST, depending on req.data.

## FileHandler Objects   FileHandler.file_open(req)

Open the file locally, if there is no host name, or the host name is 'localhost'.

Changed in version 3.2: This method is applicable only for local hostnames. When a remote hostname is given, a [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError) is raised.

## DataHandler Objects   DataHandler.data_open(req)

Read a data URL. This kind of URL contains the content encoded in the URL itself. The data URL syntax is specified in [RFC 2397](https://datatracker.ietf.org/doc/html/rfc2397.html). This implementation ignores white spaces in base64 encoded data URLs so the URL may be wrapped in whatever source file it comes from. But even though some browsers don’t mind about a missing padding at the end of a base64 encoded data URL, this implementation will raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) in that case.

## FTPHandler Objects   FTPHandler.ftp_open(req)

Open the FTP file indicated by req. The username and password are taken from the URL, with missing values defaulting to empty strings. See [ftplib.FTP.login()](https://docs.python.org/3/library/ftplib.html#ftplib.FTP.login) for the login defaults.

## CacheFTPHandler Objects

CacheFTPHandler objects are FTPHandler objects with the following additional methods:   CacheFTPHandler.setTimeout(t)

Set timeout of connections to t seconds.    CacheFTPHandler.setMaxConns(m)

Set maximum number of cached connections to m.

## UnknownHandler Objects   UnknownHandler.unknown_open()

Raise a [URLError](https://docs.python.org/3/library/urllib.error.html#urllib.error.URLError) exception.

## HTTPErrorProcessor Objects   HTTPErrorProcessor.http_response(request, response)

Process HTTP error responses.

For 2xx status codes, the response object is returned immediately.

For other status codes, this simply passes the job on to the http_error_<type>() handler methods, via OpenerDirector.error(). Eventually, HTTPDefaultErrorHandler will raise an [HTTPError](https://docs.python.org/3/library/urllib.error.html#urllib.error.HTTPError) if no other handler handles the error.    HTTPErrorProcessor.https_response(request, response)

Process HTTPS error responses.

The behavior is same as http_response().
