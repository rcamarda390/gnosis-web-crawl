---
title: "hashlib — Secure hashes and message digests: Constants   blake2b.SALT_SIZE    blake2s.SALT_SIZE"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/hashlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use hashlib — Secure hashes and message digests: Constants   blake2b.SALT_SIZE    blake2s.SALT_SIZE."
relates_to:
  - by-subject/python/3/python-3-library-hashlib.md
  - by-subject/python/3/python-3-library-hashlib-5.md
  - by-subject/python/3/python-3-library-hashlib-7.md
---

# hashlib — Secure hashes and message digests

> Source: https://docs.python.org/3/library/hashlib.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use hashlib — Secure hashes and message digests: Constants   blake2b.SALT_SIZE    blake2s.SALT_SIZE.

## Constants   blake2b.SALT_SIZE    blake2s.SALT_SIZE

Salt length (maximum length accepted by constructors).   blake2b.PERSON_SIZE    blake2s.PERSON_SIZE

Personalization string length (maximum length accepted by constructors).   blake2b.MAX_KEY_SIZE    blake2s.MAX_KEY_SIZE

Maximum key size.   blake2b.MAX_DIGEST_SIZE    blake2s.MAX_DIGEST_SIZE

Maximum digest size that the hash function can output.

## Examples

#### Simple hashing

To calculate hash of some data, you should first construct a hash object by calling the appropriate constructor function (blake2b() or blake2s()), then update it with the data by calling update() on the object, and, finally, get the digest out of the object by calling digest() (or hexdigest() for hex-encoded string).

```
>>> from hashlib import blake2b
>>> h = blake2b()
>>> h.update(b'Hello world')
>>> h.hexdigest()
'6ff843ba685842aa82031d3f53c48b66326df7639a63d128974c5c14f31a0f33343a8c65551134ed1ae0f2b0dd2bb495dc81039e3eeb0aa1bb0388bbeac29183'

```

As a shortcut, you can pass the first chunk of data to update directly to the constructor as the positional argument:

```
>>> from hashlib import blake2b
>>> blake2b(b'Hello world').hexdigest()
'6ff843ba685842aa82031d3f53c48b66326df7639a63d128974c5c14f31a0f33343a8c65551134ed1ae0f2b0dd2bb495dc81039e3eeb0aa1bb0388bbeac29183'

```

You can call hash.update() as many times as you need to iteratively update the hash:

```
>>> from hashlib import blake2b
>>> items = [b'Hello', b' ', b'world']
>>> h = blake2b()
>>> for item in items:
...     h.update(item)
...
>>> h.hexdigest()
'6ff843ba685842aa82031d3f53c48b66326df7639a63d128974c5c14f31a0f33343a8c65551134ed1ae0f2b0dd2bb495dc81039e3eeb0aa1bb0388bbeac29183'

```

#### Using different digest sizes

BLAKE2 has configurable size of digests up to 64 bytes for BLAKE2b and up to 32 bytes for BLAKE2s. For example, to replace SHA-1 with BLAKE2b without changing the size of output, we can tell BLAKE2b to produce 20-byte digests:

```
>>> from hashlib import blake2b
>>> h = blake2b(digest_size=20)
>>> h.update(b'Replacing SHA1 with the more secure function')
>>> h.hexdigest()
'd24f26cf8de66472d58d4e1b1774b4c9158b1f4c'
>>> h.digest_size
20
>>> len(h.digest())
20

```
