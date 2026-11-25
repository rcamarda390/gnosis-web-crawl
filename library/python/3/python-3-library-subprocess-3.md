---
title: "subprocess — Subprocess management: Using the subprocess Module (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/subprocess.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use subprocess — Subprocess management: Using the subprocess Module (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-subprocess.md
  - by-subject/python/3/python-3-library-subprocess-2.md
  - by-subject/python/3/python-3-library-subprocess-4.md
---

# subprocess — Subprocess management

> Source: https://docs.python.org/3/library/subprocess.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use subprocess — Subprocess management: Using the subprocess Module (cont. 3).

## Using the subprocess Module (cont. 3)

If returncode is non-zero, raise a CalledProcessError.

Added in version 3.5.     subprocess.DEVNULL

Special value that can be used as the stdin, stdout or stderr argument to Popen and indicates that the special file [os.devnull](by-subject/python/3/python-3-library-os.md) will be used.

Added in version 3.3.     subprocess.PIPE

Special value that can be used as the stdin, stdout or stderr argument to Popen and indicates that a pipe to the standard stream should be opened. Most useful with Popen.communicate().    subprocess.STDOUT

Special value that can be used as the stderr argument to Popen and indicates that standard error should go into the same handle as standard output.    exception subprocess.SubprocessError

Base class for all other exceptions from this module.

Added in version 3.3.     exception subprocess.TimeoutExpired

Subclass of SubprocessError, raised when a timeout expires while waiting for a child process.   cmd

Command that was used to spawn the child process.    timeout

Timeout in seconds.    output

Output of the child process if it was captured by run() or check_output(). Otherwise, None. This is always [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) when any output was captured regardless of the text=True setting. It may remain None instead of b'' when no output was observed.    stdout

Alias for output, for symmetry with stderr.    stderr

Stderr output of the child process if it was captured by run(). Otherwise, None. This is always [bytes](https://docs.python.org/3/builtins/stdtypes.html#bytes) when stderr output was captured regardless of the text=True setting. It may remain None instead of b'' when no stderr output was observed.

Added in version 3.3.

## Using the subprocess Module (cont. 4)

Changed in version 3.5: stdout and stderr attributes added     exception subprocess.CalledProcessError

Subclass of SubprocessError, raised when a process run by check_call(), check_output(), or run() (with check=True) returns a non-zero exit status.   returncode

Exit status of the child process, an integer. If the process exited due to a signal, this will be the negative signal number.    cmd

Command that was used to spawn the child process.    output

Output of the child process if it was captured by run() or check_output(). Otherwise, None.    stdout

Alias for output, for symmetry with stderr.    stderr

Stderr output of the child process if it was captured by run(). Otherwise, None.

Changed in version 3.5: stdout and stderr attributes added
