---
title: "hashlib — Secure hashes and message digests: File hashing"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/hashlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use hashlib — Secure hashes and message digests: File hashing."
relates_to:
  - by-subject/python/3/python-3-library-hashlib.md
  - by-subject/python/3/python-3-library-hashlib-3.md
  - by-subject/python/3/python-3-library-hashlib-5.md
---

# hashlib — Secure hashes and message digests

> Source: https://docs.python.org/3/library/hashlib.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use hashlib — Secure hashes and message digests: File hashing.

## File hashing

The hashlib module provides a helper function for efficient hashing of a file or file-like object.   hashlib.file_digest(fileobj, digest, /)

Return a digest object that has been updated with contents of file object.

fileobj must be a file-like object opened for reading in binary mode. It accepts file objects from builtin [open()](https://docs.python.org/3/builtins/functions.html#open), [BytesIO](by-subject/python/3/python-3-library-io.md) instances, SocketIO objects from [socket.socket.makefile()](https://docs.python.org/3/library/socket.html#socket.socket.makefile), and similar. fileobj must be opened in blocking mode, otherwise a [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) may be raised.

The function may bypass Python’s I/O and use the file descriptor from [fileno()](by-subject/python/3/python-3-library-io.md) directly. fileobj must be assumed to be in an unknown state after this function returns or raises. It is up to the caller to close fileobj.

digest must either be a hash algorithm name as a str, a hash constructor, or a callable that returns a hash object.

Example:

```
>>> import io, hashlib, hmac
>>> with open("library/hashlib.rst", "rb") as f:
...     digest = hashlib.file_digest(f, "sha256")
...
>>> digest.hexdigest()
'...'

```

```
>>> buf = io.BytesIO(b"somedata")
>>> mac1 = hmac.HMAC(b"key", digestmod=hashlib.sha512)
>>> digest = hashlib.file_digest(buf, lambda: mac1)

```

```
>>> digest is mac1
True
>>> mac2 = hmac.HMAC(b"key", b"somedata", digestmod=hashlib.sha512)
>>> mac1.digest() == mac2.digest()
True

```

Added in version 3.11.

Changed in version 3.14: Now raises a [BlockingIOError](https://docs.python.org/3/builtins/exceptions.html#BlockingIOError) if the file is opened in non-blocking mode. Previously, spurious null bytes were added to the digest.

## Key derivation

Key derivation and key stretching algorithms are designed for secure password hashing. Naive algorithms such as sha1(password) are not resistant against brute-force attacks. A good password hashing function must be tunable, slow, and include a [salt](https://en.wikipedia.org/wiki/Salt_%28cryptography%29).   hashlib.pbkdf2_hmac(hash_name, password, salt, iterations, dklen=None)

The function provides PKCS#5 password-based key derivation function 2. It uses HMAC as pseudorandom function.

The string hash_name is the desired name of the hash digest algorithm for HMAC, e.g. ‘sha1’ or ‘sha256’. password and salt are interpreted as buffers of bytes. Applications and libraries should limit password to a sensible length (e.g. 1024). salt should be about 16 or more bytes from a proper source, e.g. [os.urandom()](by-subject/python/3/python-3-library-os.md).

The number of iterations should be chosen based on the hash algorithm and computing power. As of 2022, hundreds of thousands of iterations of SHA-256 are suggested. For rationale as to why and how to choose what is best for your application, read Appendix A.2.2 of [NIST-SP-800-132](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-132.pdf). The answers on the [stackexchange pbkdf2 iterations question](https://security.stackexchange.com/questions/3959/recommended-of-iterations-when-using-pbkdf2-sha256/) explain in detail.

dklen is the length of the derived key in bytes. If dklen is None then the digest size of the hash algorithm hash_name is used, e.g. 64 for SHA-512.

```
>>> from hashlib import pbkdf2_hmac
>>> our_app_iters = 500_000  # Application specific, read above.
>>> dk = pbkdf2_hmac('sha256', b'password', b'bad salt' * 2, our_app_iters)
>>> dk.hex()
'15530bba69924174860db778f2c6f8104d3aaf9d26241840c8c4a641c8d000a9'

```

Function only available when Python is compiled with OpenSSL.

Added in version 3.4.
