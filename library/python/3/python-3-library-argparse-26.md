---
title: "argparse — Parser for command-line options, arguments and subcommands: Customizing file parsing   ArgumentParser.convert"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/argparse.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use argparse — Parser for command-line options, arguments and subcommands: Customizing file parsing   ArgumentParser.convert."
relates_to:
  - by-subject/python/3/python-3-library-argparse.md
  - by-subject/python/3/python-3-library-argparse-25.md
  - by-subject/python/3/python-3-library-argparse-27.md
---

# argparse — Parser for command-line options, arguments and subcommands

> Source: https://docs.python.org/3/library/argparse.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use argparse — Parser for command-line options, arguments and subcommands: Customizing file parsing   ArgumentParser.convert.

## Customizing file parsing   ArgumentParser.convert_arg_line_to_args(arg_line)

Arguments that are read from a file (see the fromfile_prefix_chars keyword argument to the ArgumentParser constructor) are read one argument per line. convert_arg_line_to_args() can be overridden for fancier reading.

This method takes a single argument arg_line which is a string read from the argument file. It returns a list of arguments parsed from this string. The method is called once per line read from the argument file, in order.

A useful override of this method is one that treats each space-separated word as an argument. The following example demonstrates how to do this:

```
class MyArgumentParser(argparse.ArgumentParser):
    def convert_arg_line_to_args(self, arg_line):
        return arg_line.split()

```

Note that with this override an argument can no longer contain spaces, since each space-separated word becomes a separate argument.

## Exiting methods   ArgumentParser.exit(status=0, message=None)

This method terminates the program, exiting with the specified status and, if given, it prints a message to [sys.stderr](by-subject/python/3/python-3-library-sys.md) before that. The user can override this method to handle these steps differently:

```
class ErrorCatchingArgumentParser(argparse.ArgumentParser):
    def exit(self, status=0, message=None):
        if status:
            raise Exception(f'Exiting because of an error: {message}')
        exit(status)

```

     ArgumentParser.error(message)

This method prints a usage message, including the message, to [sys.stderr](by-subject/python/3/python-3-library-sys.md) and terminates the program with a status code of 2.

## Intermixed parsing   ArgumentParser.parse_intermixed_args(args=None, namespace=None)    ArgumentParser.parse_known_intermixed_args(args=None, namespace=None)

A number of Unix commands allow the user to intermix optional arguments with positional arguments. The parse_intermixed_args() and parse_known_intermixed_args() methods support this parsing style.

These parsers do not support all the argparse features, and will raise exceptions if unsupported features are used. In particular, subparsers, positional arguments with nargs=argparse.REMAINDER, and mutually exclusive groups that include both optionals and positionals are not supported.

The following example shows the difference between parse_known_args() and parse_intermixed_args(): the former returns ['2', '3'] as unparsed arguments, while the latter collects all the positionals into rest.

```
>>> parser = argparse.ArgumentParser()
>>> parser.add_argument('--foo')
>>> parser.add_argument('cmd')
>>> parser.add_argument('rest', nargs='*', type=int)
>>> parser.parse_known_args('doit 1 --foo bar 2 3'.split())
(Namespace(cmd='doit', foo='bar', rest=[1]), ['2', '3'])
>>> parser.parse_intermixed_args('doit 1 --foo bar 2 3'.split())
Namespace(cmd='doit', foo='bar', rest=[1, 2, 3])

```

parse_known_intermixed_args() returns a two item tuple containing the populated namespace and the list of remaining argument strings. parse_intermixed_args() raises an error if there are any remaining unparsed argument strings.

Added in version 3.7.
