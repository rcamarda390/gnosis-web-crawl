---
title: "urllib.request — Extensible library for opening URLs: Request Objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: Request Objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-7.md
  - by-subject/python/3/python-3-library-urllib-request-9.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: Request Objects (cont. 1).

## Request Objects (cont. 1)

Return a string indicating the HTTP request method. If Request.method is not None, return its value, otherwise return 'GET' if Request.data is None, or 'POST' if it’s not. This is only meaningful for HTTP requests.

Changed in version 3.3: get_method now looks at the value of Request.method.     Request.add_header(key, val)

Add another header to the request. Headers are currently ignored by all handlers except HTTP handlers, where they are added to the list of headers sent to the server. Note that there cannot be more than one header with the same name, and later calls will overwrite previous calls in case the key collides. Currently, this is no loss of HTTP functionality, since all headers which have meaning when used more than once have a (header-specific) way of gaining the same functionality using only one header. Note that headers added using this method are also added to redirected requests.    Request.add_unredirected_header(key, header)

Add a header that will not be added to a redirected request.    Request.has_header(header)

Return whether the instance has the named header (checks both regular and unredirected).    Request.remove_header(header)

Remove named header from the request instance (both from regular and unredirected headers).

Added in version 3.4.     Request.get_full_url()

Return the URL given in the constructor.

Changed in version 3.4.

Returns Request.full_url    Request.set_proxy(host, type)

Prepare the request by connecting to a proxy server. The host and type will replace those of the instance, and the instance’s selector will be the original URL given in the constructor.    Request.get_header(header_name, default=None)

Return the value of the given header. If the header is not present, return the default value.    Request.header_items()

## Request Objects (cont. 2)

Return a list of tuples (header_name, header_value) of the Request headers.

Changed in version 3.4: The request methods add_data, has_data, get_data, get_type, get_host, get_selector, get_origin_req_host and is_unverifiable that were deprecated since 3.3 have been removed.

## OpenerDirector Objects

OpenerDirector instances have the following methods:   OpenerDirector.add_handler(handler)

handler should be an instance of BaseHandler. The following methods are searched, and added to the possible chains (note that HTTP errors are a special case). Note that, in the following, protocol should be replaced with the actual protocol to handle, for example http_response() would be the HTTP protocol response handler. Also type should be replaced with the actual HTTP code, for example http_error_404() would handle HTTP 404 errors.
- <protocol>_open() — signal that the handler knows how to open protocol URLs.

See BaseHandler.<protocol>_open() for more information.
- http_error_<type>() — signal that the handler knows how to handle HTTP errors with HTTP error code type.

See BaseHandler.http_error_<nnn>() for more information.
- <protocol>_error() — signal that the handler knows how to handle errors from (non-http) protocol.
- <protocol>_request() — signal that the handler knows how to pre-process protocol requests.

See BaseHandler.<protocol>_request() for more information.
- <protocol>_response() — signal that the handler knows how to post-process protocol responses.

See BaseHandler.<protocol>_response() for more information.      OpenerDirector.open(url, data=None[, timeout])
