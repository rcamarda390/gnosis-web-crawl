---
title: "shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/shutil.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-shutil.md
  - by-subject/python/3/python-3-library-shutil-4.md
  - by-subject/python/3/python-3-library-shutil-6.md
---

# shutil — High-level file operations

> Source: https://docs.python.org/3/library/shutil.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use shutil — High-level file operations: Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 7).

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 7)

If onexc is provided, it must be a callable that accepts three parameters: function, path, and excinfo.

The first parameter, function, is the function which raised the exception; it depends on the platform and implementation. The second parameter, path, will be the path name passed to function. The third parameter, excinfo, is the exception that was raised. Exceptions raised by onexc will not be caught.

The deprecated onerror is similar to onexc, except that the third parameter it receives is the tuple returned from [sys.exc_info()](by-subject/python/3/python-3-library-sys.md).

See also

rmtree example for an example of handling the removal of a directory tree that contains read-only files.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.rmtree with arguments path, dir_fd.

Changed in version 3.3: Added a symlink attack resistant version that is used automatically if platform supports fd-based functions.

Changed in version 3.8: On Windows, will no longer delete the contents of a directory junction before removing the junction.

Changed in version 3.11: Added the dir_fd parameter.

Changed in version 3.12: Added the onexc parameter, deprecated onerror.

Changed in version 3.13: rmtree() now ignores [FileNotFoundError](https://docs.python.org/3/builtins/exceptions.html#FileNotFoundError) exceptions for all but the top-level path. Exceptions other than [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) and subclasses of OSError are now always propagated to the caller.    rmtree.avoids_symlink_attacks

Indicates whether the current platform and implementation provides a symlink attack resistant version of rmtree(). Currently this is only true for platforms supporting fd-based directory access functions.

Added in version 3.3.      shutil.move(src, dst, copy_function=copy2)

Recursively move a file or directory (src) to another location and return the destination.

## Directory and files operations   shutil.copyfileobj(fsrc, fdst[, length]) (cont. 8)

If dst is an existing directory or a symlink to a directory, then src is moved inside that directory. The destination path in that directory must not already exist.

If dst already exists but is not a directory, it may be overwritten depending on [os.rename()](by-subject/python/3/python-3-library-os.md) semantics.

[os.rename()](by-subject/python/3/python-3-library-os.md) is preferably used internally when src and the destination are on the same filesystem. In case os.rename() fails due to [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) (e.g. the user has write permission to the destination file but not to its parent directory), this method falls back to using copy_function, in which case src is copied to the destination using copy_function and then removed.

In case of symlinks, a new symlink pointing to the target of src will be created in or as the destination, and src will be removed.

If copy_function is given, it must be a callable that takes two arguments, src and the destination, and will be used to copy src to the destination if [os.rename()](by-subject/python/3/python-3-library-os.md) cannot be used. If the source is a directory, copytree() is called, passing it the copy_function. The default copy_function is copy2(). Using copy() as the copy_function allows the move to succeed when it is not possible to also copy the metadata, at the expense of not copying any of the metadata.

Raises an [auditing event](by-subject/python/3/python-3-library-sys.md) shutil.move with arguments src, dst.

Changed in version 3.3: Added explicit symlink handling for foreign filesystems, thus adapting it to the behavior of GNU’s mv. Now returns dst.

Changed in version 3.5: Added the copy_function keyword argument.

Changed in version 3.8: Platform-specific fast-copy syscalls may be used internally in order to copy the file more efficiently. See Platform-dependent efficient copy operations section.
