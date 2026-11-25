---
title: "urllib.request — Extensible library for opening URLs: Examples (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/urllib.request.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use urllib.request — Extensible library for opening URLs: Examples (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-urllib-request.md
  - by-subject/python/3/python-3-library-urllib-request-14.md
  - by-subject/python/3/python-3-library-urllib-request-16.md
---

# urllib.request — Extensible library for opening URLs

> Source: https://docs.python.org/3/library/urllib.request.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use urllib.request — Extensible library for opening URLs: Examples (cont. 2).

## Examples (cont. 2)

```
import urllib.request
# Create an OpenerDirector with support for Basic HTTP Authentication...
auth_handler = urllib.request.HTTPBasicAuthHandler()
auth_handler.add_password(realm='PDQ Application',
                          uri='https://mahler:8092/site-updates.py',
                          user='klem',
                          passwd='kadidd!ehopper')
opener = urllib.request.build_opener(auth_handler)
# ...and install it globally so it can be used with urlopen.
urllib.request.install_opener(opener)
with urllib.request.urlopen('http://www.example.com/login.html') as f:
    print(f.read().decode('utf-8'))

```

build_opener() provides many handlers by default, including a ProxyHandler. By default, ProxyHandler uses the environment variables named <scheme>_proxy, where <scheme> is the URL scheme involved. For example, the http_proxy environment variable is read to obtain the HTTP proxy’s URL.

This example replaces the default ProxyHandler with one that uses programmatically supplied proxy URLs, and adds proxy authorization support with ProxyBasicAuthHandler.

```
proxy_handler = urllib.request.ProxyHandler({'http': 'http://www.example.com:3128/'})
proxy_auth_handler = urllib.request.ProxyBasicAuthHandler()
proxy_auth_handler.add_password('realm', 'host', 'username', 'password')

opener = urllib.request.build_opener(proxy_handler, proxy_auth_handler)
# This time, rather than install the OpenerDirector, we use it directly:
with opener.open('http://www.example.com/login.html') as f:
   print(f.read().decode('utf-8'))

```

## Examples (cont. 3)

Proxy auto-config (PAC) files select a proxy for each URL, so they cannot be described by the proxies mapping that ProxyHandler expects. The [pypac](https://pypi.org/project/pypac/) package finds and evaluates PAC files; its ProxyResolver can be used to write a handler that consults the PAC file once per request:

```
import urllib.error
import urllib.request
from pypac import get_pac
from pypac.resolver import ProxyResolver

class PACProxyHandler(urllib.request.ProxyHandler):

    def __init__(self, resolver):
        self.resolver = resolver
        # An empty mapping suppresses the <protocol>_open methods that
        # ProxyHandler would make from a static proxies mapping.
        super().__init__({})

    def _pac_open(self, req, protocol):
        proxy = self.resolver.get_proxy(req.full_url)
        if proxy is None:
            raise urllib.error.URLError('no proxy available')
        if proxy == 'DIRECT':
            return None  # continue with the remaining handlers
        if proxy.startswith('socks'):
            raise urllib.error.URLError('SOCKS proxies are not supported')
        return self.proxy_open(req, proxy, protocol)

    def http_open(self, req):
        return self._pac_open(req, 'http')

    def https_open(self, req):
        return self._pac_open(req, 'https')

opener = urllib.request.build_opener(PACProxyHandler(ProxyResolver(get_pac())))
with opener.open('http://www.example.com/') as f:
    print(f.read().decode('utf-8'))

```

Note that a PAC file may also select a SOCKS proxy, which urllib.request cannot use, and that the no_proxy environment variable and the operating system’s proxy bypass list still apply to requests the PAC file assigned to a proxy.

Adding HTTP headers:

Use the headers argument to the Request constructor, or:
