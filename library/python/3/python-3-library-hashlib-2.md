---
title: "hashlib — Secure hashes and message digests: Hash algorithms (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/hashlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use hashlib — Secure hashes and message digests: Hash algorithms (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-hashlib.md
  - by-subject/python/3/python-3-library-hashlib-3.md
---

# hashlib — Secure hashes and message digests

> Source: https://docs.python.org/3/library/hashlib.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use hashlib — Secure hashes and message digests: Hash algorithms (cont. 1).

## Hash algorithms (cont. 1)

Additional algorithms may also be available if your Python distribution’s hashlib was linked against a build of OpenSSL that provides others. Others are not guaranteed available on all installations and will only be accessible by name via new(). See algorithms_available.

Warning

Some algorithms have known hash collision weaknesses (including MD5 and SHA1). Refer to [Attacks on cryptographic hash algorithms](https://en.wikipedia.org/wiki/Cryptographic_hash_function#Attacks_on_cryptographic_hash_algorithms) and the hashlib-seealso section at the end of this document.

Added in version 3.6: SHA3 (Keccak) and SHAKE constructors sha3_224(), sha3_256(), sha3_384(), sha3_512(), shake_128(), shake_256() were added. blake2b() and blake2s() were added.

Changed in version 3.9: All hashlib constructors take a keyword-only argument usedforsecurity with default value True. A false value allows the use of insecure and blocked hashing algorithms in restricted environments. False indicates that the hashing algorithm is not used in a security context, e.g. as a non-cryptographic one-way compression function.

Changed in version 3.9: Hashlib now uses SHA3 and SHAKE from OpenSSL if it provides it.

Changed in version 3.12: For any of the MD5, SHA1, SHA2, or SHA3 algorithms that the linked OpenSSL does not provide we fall back to a verified implementation from the [HACL* project](https://github.com/hacl-star/hacl-star).

Deprecated since version 3.15, will be removed in version 3.19: The undocumented string keyword parameter in _hashlib.new() and hash-named constructors such as _md5.md5() is deprecated. Prefer passing the initial data as a positional argument for maximum backwards compatibility.

## Usage

To obtain the digest of the byte string b"Nobody inspects the spammish repetition":

```
>>> import hashlib
>>> m = hashlib.sha256()
>>> m.update(b"Nobody inspects")
>>> m.update(b" the spammish repetition")
>>> m.digest()
b'\x03\x1e\xdd}Ae\x15\x93\xc5\xfe\\\x00o\xa5u+7\xfd\xdf\xf7\xbcN\x84:\xa6\xaf\x0c\x95\x0fK\x94\x06'
>>> m.hexdigest()
'031edd7d41651593c5fe5c006fa5752b37fddff7bc4e843aa6af0c950f4b9406'

```

More condensed:

```
>>> hashlib.sha256(b"Nobody inspects the spammish repetition").hexdigest()
'031edd7d41651593c5fe5c006fa5752b37fddff7bc4e843aa6af0c950f4b9406'

```

## Constructors   hashlib.new(name, [data, ]*, usedforsecurity=True)

Is a generic constructor that takes the string name of the desired algorithm as its first parameter. It also exists to allow access to the above listed hashes as well as any other algorithms that your OpenSSL library may offer.

Using new() with an algorithm name:

```
>>> h = hashlib.new('sha256')
>>> h.update(b"Nobody inspects the spammish repetition")
>>> h.hexdigest()
'031edd7d41651593c5fe5c006fa5752b37fddff7bc4e843aa6af0c950f4b9406'

```

    hashlib.md5([data, ]*, usedforsecurity=True)    hashlib.sha1([data, ]*, usedforsecurity=True)    hashlib.sha224([data, ]*, usedforsecurity=True)    hashlib.sha256([data, ]*, usedforsecurity=True)    hashlib.sha384([data, ]*, usedforsecurity=True)    hashlib.sha512([data, ]*, usedforsecurity=True)    hashlib.sha3_224([data, ]*, usedforsecurity=True)    hashlib.sha3_256([data, ]*, usedforsecurity=True)    hashlib.sha3_384([data, ]*, usedforsecurity=True)    hashlib.sha3_512([data, ]*, usedforsecurity=True)

Named constructors such as these are faster than passing an algorithm name to new().
