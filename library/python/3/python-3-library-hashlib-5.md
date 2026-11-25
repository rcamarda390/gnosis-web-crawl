---
title: "hashlib — Secure hashes and message digests: Key derivation (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/hashlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use hashlib — Secure hashes and message digests: Key derivation (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-hashlib.md
  - by-subject/python/3/python-3-library-hashlib-4.md
  - by-subject/python/3/python-3-library-hashlib-6.md
---

# hashlib — Secure hashes and message digests

> Source: https://docs.python.org/3/library/hashlib.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use hashlib — Secure hashes and message digests: Key derivation (cont. 1).

## Key derivation (cont. 1)

Changed in version 3.12: Function now only available when Python is built with OpenSSL. The slow pure Python implementation has been removed.     hashlib.scrypt(password, *, salt, n, r, p, maxmem=0, dklen=64)

The function provides scrypt password-based key derivation function as defined in [RFC 7914](https://datatracker.ietf.org/doc/html/rfc7914.html).

password and salt must be [bytes-like objects](https://docs.python.org/3/glossary.html#term-bytes-like-object). Applications and libraries should limit password to a sensible length (e.g. 1024). salt should be about 16 or more bytes from a proper source, e.g. [os.urandom()](by-subject/python/3/python-3-library-os.md).

n is the CPU/Memory cost factor, r the block size, p parallelization factor and maxmem limits memory (OpenSSL 1.1.0 defaults to 32 MiB). dklen is the length of the derived key in bytes.

Added in version 3.6.

## BLAKE2

[BLAKE2](https://www.blake2.net) is a cryptographic hash function defined in [RFC 7693](https://datatracker.ietf.org/doc/html/rfc7693.html) that comes in two flavors:
- BLAKE2b, optimized for 64-bit platforms and produces digests of any size between 1 and 64 bytes,
- BLAKE2s, optimized for 8- to 32-bit platforms and produces digests of any size between 1 and 32 bytes.

BLAKE2 supports keyed mode (a faster and simpler replacement for [HMAC](https://en.wikipedia.org/wiki/Hash-based_message_authentication_code)), salted hashing, personalization, and tree hashing.

Hash objects from this module follow the API of standard library’s hashlib objects.

## Creating hash objects

New hash objects are created by calling constructor functions:   hashlib.blake2b(data=b'', *, digest_size=64, key=b'', salt=b'', person=b'', fanout=1, depth=1, leaf_size=0, node_offset=0, node_depth=0, inner_size=0, last_node=False, usedforsecurity=True)    hashlib.blake2s(data=b'', *, digest_size=32, key=b'', salt=b'', person=b'', fanout=1, depth=1, leaf_size=0, node_offset=0, node_depth=0, inner_size=0, last_node=False, usedforsecurity=True)

These functions return the corresponding hash objects for calculating BLAKE2b or BLAKE2s. They optionally take these general parameters:
- data: initial chunk of data to hash, which must be [bytes-like object](https://docs.python.org/3/glossary.html#term-bytes-like-object). It can be passed only as positional argument.
- digest_size: size of output digest in bytes.
- key: key for keyed hashing (up to 64 bytes for BLAKE2b, up to 32 bytes for BLAKE2s).
- salt: salt for randomized hashing (up to 16 bytes for BLAKE2b, up to 8 bytes for BLAKE2s).
- person: personalization string (up to 16 bytes for BLAKE2b, up to 8 bytes for BLAKE2s).

The following table shows limits for general parameters (in bytes):

|  Hash |   digest_size |   len(key) |   len(salt) |   len(person) |
|  BLAKE2b |   64 |   64 |   16 |   16 |
|  BLAKE2s |   32 |   32 |   8 |   8 |

Note

BLAKE2 specification defines constant lengths for salt and personalization parameters, however, for convenience, this implementation accepts byte strings of any size up to the specified length. If the length of the parameter is less than specified, it is padded with zeros, thus, for example, b'salt' and b'salt\x00' is the same value. (This is not the case for key.)

These sizes are available as module constants described below.

## Creating hash objects (cont. 1)

Constructor functions also accept the following tree hashing parameters:
- fanout: fanout (0 to 255, 0 if unlimited, 1 in sequential mode).
- depth: maximal depth of tree (1 to 255, 255 if unlimited, 1 in sequential mode).
- leaf_size: maximal byte length of leaf (0 to 232-1, 0 if unlimited or in sequential mode).
- node_offset: node offset (0 to 264-1 for BLAKE2b, 0 to 2**48-1 for BLAKE2s, 0 for the first, leftmost, leaf, or in sequential mode).
- node_depth: node depth (0 to 255, 0 for leaves, or in sequential mode).
- inner_size: inner digest size (0 to 64 for BLAKE2b, 0 to 32 for BLAKE2s, 0 in sequential mode).
- last_node: boolean indicating whether the processed node is the last one (False for sequential mode).

See section 2.10 in [BLAKE2 specification](https://www.blake2.net/blake2_20130129.pdf) for comprehensive review of tree hashing.
