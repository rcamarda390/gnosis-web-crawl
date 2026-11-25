---
title: "argparse — Parser for command-line options, arguments and subcommands: nargs (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/argparse.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use argparse — Parser for command-line options, arguments and subcommands: nargs (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-argparse.md
  - by-subject/python/3/python-3-library-argparse-11.md
  - by-subject/python/3/python-3-library-argparse-13.md
---

# argparse — Parser for command-line options, arguments and subcommands

> Source: https://docs.python.org/3/library/argparse.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use argparse — Parser for command-line options, arguments and subcommands: nargs (cont. 1).

## nargs (cont. 1)

```
>>> parser = argparse.ArgumentParser()
>>> parser.add_argument('infile', nargs='?')
>>> parser.add_argument('outfile', nargs='?')
>>> parser.parse_args(['input.txt', 'output.txt'])
Namespace(infile='input.txt', outfile='output.txt')
>>> parser.parse_args(['input.txt'])
Namespace(infile='input.txt', outfile=None)
>>> parser.parse_args([])
Namespace(infile=None, outfile=None)

```

- '*'. All command-line arguments present are gathered into a list. Note that it generally doesn’t make much sense to have more than one positional argument with nargs='*', but multiple optional arguments with nargs='*' is possible. For example:

```
>>> parser = argparse.ArgumentParser()
>>> parser.add_argument('--foo', nargs='*')
>>> parser.add_argument('--bar', nargs='*')
>>> parser.add_argument('baz', nargs='*')
>>> parser.parse_args('a b --foo x y --bar 1 2'.split())
Namespace(bar=['1', '2'], baz=['a', 'b'], foo=['x', 'y'])

```

- '+'. Just like '*', all command-line arguments present are gathered into a list. Additionally, an error message will be generated if there wasn’t at least one command-line argument present. For example:

```
>>> parser = argparse.ArgumentParser(prog='PROG')
>>> parser.add_argument('foo', nargs='+')
>>> parser.parse_args(['a', 'b'])
Namespace(foo=['a', 'b'])
>>> parser.parse_args([])
usage: PROG [-h] foo [foo ...]
PROG: error: the following arguments are required: foo

```

- argparse.REMAINDER. Remaining command-line arguments are gathered into a list, including strings that look like options. This is useful for forwarding arguments to another command. A common pattern is a final positional argument after a command name; options for the outer parser must precede that command:

## nargs (cont. 2)

```
>>> parser = argparse.ArgumentParser()
>>> parser.add_argument('--foo')
>>> parser.add_argument('command')
>>> parser.add_argument('args', nargs=argparse.REMAINDER)
>>> parser.parse_args('--foo B cmd --foo C'.split())
Namespace(foo='B', command='cmd', args=['--foo', 'C'])
>>> parser.parse_args(['cmd'])
Namespace(foo=None, command='cmd', args=[])

```

When the remainder is the first positional argument, leading options are still parsed normally. It starts with the first positional value, or with --. In a subparser, the subcommand name has already been consumed by the parent parser and does not start the remainder. Any -- consumed by the remainder is retained:

```
>>> parser = argparse.ArgumentParser()
>>> parser.add_argument('args', nargs=argparse.REMAINDER)
>>> parser.parse_args(['--', '--foo', 'B'])
Namespace(args=['--', '--foo', 'B'])

```

For an optional argument, supply the option separately from its values:

```
>>> parser = argparse.ArgumentParser()
>>> parser.add_argument('--forward', nargs=argparse.REMAINDER)
>>> parser.parse_args('--forward --foo B --'.split())
Namespace(forward=['--foo', 'B', '--'])
>>> parser.parse_args(['--forward'])
Namespace(forward=[])

```

An attached value such as --forward=value supplies only that value; subsequent arguments are parsed normally.

Changed in version 3.15: Optional arguments with nargs=argparse.REMAINDER consume -- and subsequent arguments instead of stopping at --.

With the default 'store' action, an empty positional remainder ignores default and produces []. The choices restriction is not applied to the remainder.

If the nargs keyword argument is not provided, the number of arguments consumed is determined by the action. Generally this means a single command-line argument will be consumed and a single item (not a list) will be produced. Actions that do not consume command-line arguments (e.g. 'store_const') set nargs=0.
