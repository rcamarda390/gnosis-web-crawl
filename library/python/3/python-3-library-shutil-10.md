---
title: "shutil — High-level file operations: Archiving operations (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Archiving operations (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-9.md
  - by-subject/python/3/python-3-library-shutil-11.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Archiving operations (cont. 4).

## Archiving operations (cont. 4)

description can be provided to describe the format, and will be returned by the get_unpack_formats() function.    shutil.unregister_unpack_format(name)

Unregister an unpack format. name is the name of the format.    shutil.get_unpack_formats()

Return a list of all registered formats for unpacking. Each element of the returned sequence is a tuple (name, extensions, description).

By default shutil provides these formats:
- zip: ZIP file (unpacking compressed files works only if the corresponding module is available).
- tar: uncompressed tar file.
- gztar: gzip’ed tar-file (if the [zlib](https://docs.python.org/3/library/zlib.html#module-zlib) module is available).
- bztar: bzip2’ed tar-file (if the [bz2](https://docs.python.org/3/library/bz2.html#module-bz2) module is available).
- xztar: xz’ed tar-file (if the [lzma](https://docs.python.org/3/library/lzma.html#module-lzma) module is available).
- zstdtar: Zstandard compressed tar-file (if the [compression.zstd](https://docs.python.org/3/library/compression.zstd.html#module-compression.zstd) module is available).

You can register new formats or provide your own unpacker for any existing formats, by using register_unpack_format().

## Archiving example

In this example, we create a gzip’ed tar-file archive containing all files found in the .ssh directory of the user:

```
>>> from shutil import make_archive
>>> import os
>>> archive_name = os.path.expanduser(os.path.join('~', 'myarchive'))
>>> root_dir = os.path.expanduser(os.path.join('~', '.ssh'))
>>> make_archive(archive_name, 'gztar', root_dir)
'/Users/tarek/myarchive.tar.gz'

```

The resulting archive contains:

```
$ tar -tzvf /Users/tarek/myarchive.tar.gz
drwx------ tarek/staff       0 2010-02-01 16:23:40 ./
-rw-r--r-- tarek/staff     609 2008-06-09 13:26:54 ./authorized_keys
-rwxr-xr-x tarek/staff      65 2008-06-09 13:26:54 ./config
-rwx------ tarek/staff     668 2008-06-09 13:26:54 ./id_dsa
-rwxr-xr-x tarek/staff     609 2008-06-09 13:26:54 ./id_dsa.pub
-rw------- tarek/staff    1675 2008-06-09 13:26:54 ./id_rsa
-rw-r--r-- tarek/staff     397 2008-06-09 13:26:54 ./id_rsa.pub
-rw-r--r-- tarek/staff   37192 2010-02-06 18:23:10 ./known_hosts

```

## Archiving example with base_dir

In this example, similar to the one above, we show how to use make_archive(), but this time with the usage of base_dir. We now have the following directory structure:

```
$ tree tmp
tmp
└── root
    └── structure
        ├── content
            └── please_add.txt
        └── do_not_add.txt

```

In the final archive, please_add.txt should be included, but do_not_add.txt should not. Therefore we use the following:

```
>>> from shutil import make_archive
>>> import os
>>> archive_name = os.path.expanduser(os.path.join('~', 'myarchive'))
>>> make_archive(
...     archive_name,
...     'tar',
...     root_dir='tmp/root',
...     base_dir='structure/content',
... )
'/Users/tarek/myarchive.tar'

```

Listing the files in the resulting archive gives us:

```
$ python -m tarfile -l /Users/tarek/myarchive.tar
structure/content/
structure/content/please_add.txt

```
