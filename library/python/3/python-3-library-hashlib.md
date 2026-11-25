---
title: "hashlib — Secure hashes and message digests"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/hashlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use hashlib — Secure hashes and message digests."
relates_to:
  - by-subject/python/3/python-3-library-hashlib-2.md
---

# hashlib — Secure hashes and message digests

> Source: https://docs.python.org/3/library/hashlib.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use hashlib — Secure hashes and message digests.

Source code: [Lib/hashlib.py](https://github.com/python/cpython/tree/3.15/Lib/hashlib.py)

This module implements a common interface to many different hash algorithms. Included are the FIPS secure hash algorithms SHA224, SHA256, SHA384, SHA512, (defined in [the FIPS 180-4 standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)), the SHA-3 series (defined in [the FIPS 202 standard](https://csrc.nist.gov/pubs/fips/202/final)) as well as the legacy algorithms SHA1 ([formerly part of FIPS](https://csrc.nist.gov/news/2023/decision-to-revise-fips-180-4)) and the MD5 algorithm (defined in internet [RFC 1321](https://datatracker.ietf.org/doc/html/rfc1321.html)).

Note

If you want the adler32 or crc32 hash functions, they are available in the [zlib](https://docs.python.org/3/library/zlib.html#module-zlib) module.

## Hash algorithms

There is one constructor method named for each type of hash. All return a hash object with the same simple interface. For example: use sha256() to create a SHA-256 hash object. You can now feed this object with [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object) (normally [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes)) using the update method. At any point you can ask it for the digest of the concatenation of the data fed to it so far using the digest() or hexdigest() methods.

To allow multithreading, the Python [GIL](https://docs.python.org/3/glossary.html#term-GIL) is released while computing a hash supplied more than 2047 bytes of data at once in its constructor or .update method.

Constructors for hash algorithms that are always present in this module are md5(), sha1(), sha224(), sha256(), sha384(), sha512(), sha3_224(), sha3_256(), sha3_384(), sha3_512(), shake_128(), shake_256(), blake2b(), and blake2s(). These correspond to algorithms_guaranteed.

Any of these may nonetheless be missing or blocked in unusual environments, such as a rare “FIPS compliant” build of Python or when OpenSSL’s “FIPS mode” is configured to exclude some algorithms from its default provider. Calling the constructor of an algorithm that is unavailable raises [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).
