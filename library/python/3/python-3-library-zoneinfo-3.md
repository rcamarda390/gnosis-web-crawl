---
title: "zoneinfo — IANA time zone support: The ZoneInfo class   class zoneinfo.ZoneInfo(key)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/zoneinfo.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use zoneinfo — IANA time zone support: The ZoneInfo class   class zoneinfo.ZoneInfo(key)."
relates_to:
  - by-subject/python/3/python-3-library-zoneinfo.md
  - by-subject/python/3/python-3-library-zoneinfo-2.md
  - by-subject/python/3/python-3-library-zoneinfo-4.md
---

# zoneinfo — IANA time zone support

> Source: https://docs.python.org/3/library/zoneinfo.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use zoneinfo — IANA time zone support: The ZoneInfo class   class zoneinfo.ZoneInfo(key).

## The ZoneInfo class   class zoneinfo.ZoneInfo(key)

A concrete [datetime.tzinfo](by-subject/python/3/python-3-library-datetime.md) subclass that represents an IANA time zone specified by the string key. Calls to the primary constructor will always return objects that compare identically; put another way, barring cache invalidation via ZoneInfo.clear_cache(), for all values of key, the following assertion will always be true:

```
a = ZoneInfo(key)
b = ZoneInfo(key)
assert a is b

```

key must be in the form of a relative, normalized POSIX path, with no up-level references. The constructor will raise [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if a non-conforming key is passed.

If no file matching key is found, the constructor will raise ZoneInfoNotFoundError.

The ZoneInfo class has two alternate constructors:   classmethod ZoneInfo.from_file(file_obj, /, key=None)

Constructs a ZoneInfo object from a file-like object returning bytes (e.g. a file opened in binary mode or an [io.BytesIO](by-subject/python/3/python-3-library-io.md) object). Unlike the primary constructor, this always constructs a new object.

The key parameter sets the name of the zone for the purposes of [__str__()](https://docs.python.org/3/reference/datamodel.html#object.__str__) and [__repr__()](https://docs.python.org/3/reference/datamodel.html#object.__repr__).

Objects created via this constructor cannot be pickled (see pickling).

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised if the data read from file_obj is not a valid TZif file.    classmethod ZoneInfo.no_cache(key)

An alternate constructor that bypasses the constructor’s cache. It is identical to the primary constructor, but returns a new object on each call. This is most likely to be useful for testing or demonstration purposes, but it can also be used to create a system with a different cache invalidation strategy.

Objects created via this constructor will also bypass the cache of a deserializing process when unpickled.

Caution

## The ZoneInfo class   class zoneinfo.ZoneInfo(key) (cont. 1)

Using this constructor may change the semantics of your datetimes in surprising ways, only use it if you know that you need to.

The following class methods are also available:   classmethod ZoneInfo.clear_cache(*, only_keys=None)

A method for invalidating the cache on the ZoneInfo class. If no arguments are passed, all caches are invalidated and the next call to the primary constructor for each key will return a new instance.

If an iterable of key names is passed to the only_keys parameter, only the specified keys will be removed from the cache. Keys passed to only_keys but not found in the cache are ignored.

Warning

Invoking this function may change the semantics of datetimes using ZoneInfo in surprising ways; this modifies module state and thus may have wide-ranging effects. Only use it if you know that you need to.

The class has one attribute:   ZoneInfo.key

This is a read-only [attribute](https://docs.python.org/3/glossary.html#term-attribute) that returns the value of key passed to the constructor, which should be a lookup key in the IANA time zone database (e.g. America/New_York, Europe/Paris or Asia/Tokyo).

For zones constructed from file without specifying a key parameter, this will be set to None.

Note

Although it is a somewhat common practice to expose these to end users, these values are designed to be primary keys for representing the relevant zones and not necessarily user-facing elements. Projects like CLDR (the Unicode Common Locale Data Repository) can be used to get more user-friendly strings from these keys.
