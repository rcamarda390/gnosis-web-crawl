---
title: "pathlib — Object-oriented filesystem paths: Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, pr"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/pathlib.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use pathlib — Object-oriented filesystem paths: Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, pr."
relates_to:
  - by-subject/python/3/python-3-library-pathlib.md
  - by-subject/python/3/python-3-library-pathlib-15.md
  - by-subject/python/3/python-3-library-pathlib-17.md
---

# pathlib — Object-oriented filesystem paths

> Source: https://docs.python.org/3/library/pathlib.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use pathlib — Object-oriented filesystem paths: Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, pr.

## Copying, moving and deleting   Path.copy(target, *, follow_symlinks=True, preserve_metadata=False) (cont. 2)

Changed in version 3.8: The missing_ok parameter was added.     Path.rmdir()

Remove this directory. The directory must be empty.

## Permissions and ownership   Path.owner(*, follow_symlinks=True)

Return the name of the user owning the file. [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError) is raised if the file’s user identifier (UID) isn’t found in the system database.

This method normally follows symlinks; to get the owner of the symlink, add the argument follow_symlinks=False.

Changed in version 3.13: Raises UnsupportedOperation if the [pwd](https://docs.python.org/3/library/pwd.html#module-pwd) module is not available. In earlier versions, [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) was raised.

Changed in version 3.13: The follow_symlinks parameter was added.     Path.group(*, follow_symlinks=True)

Return the name of the group owning the file. [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError) is raised if the file’s group identifier (GID) isn’t found in the system database.

This method normally follows symlinks; to get the group of the symlink, add the argument follow_symlinks=False.

Changed in version 3.13: Raises UnsupportedOperation if the [grp](https://docs.python.org/3/library/grp.html#module-grp) module is not available. In earlier versions, [NotImplementedError](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) was raised.

Changed in version 3.13: The follow_symlinks parameter was added.     Path.chmod(mode, *, follow_symlinks=True)

Change the file mode and permissions, like [os.chmod()](by-subject/python/3/python-3-library-os.md).

This method normally follows symlinks. Some Unix flavours support changing permissions on the symlink itself; on these platforms you may add the argument follow_symlinks=False, or use lchmod().

```
>>> p = Path('setup.py')
>>> p.stat().st_mode
33277
>>> p.chmod(0o444)
>>> p.stat().st_mode
33060

```

Changed in version 3.10: The follow_symlinks parameter was added.     Path.lchmod(mode)

Like Path.chmod() but, if the path points to a symbolic link, the symbolic link’s mode is changed rather than its target’s.
