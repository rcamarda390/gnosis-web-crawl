---
title: "configparser — Configuration file parser"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/configparser.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use configparser — Configuration file parser."
relates_to:
  - by-subject/python/3/python-3-library-configparser-2.md
---

# configparser — Configuration file parser

> Source: https://docs.python.org/3/library/configparser.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use configparser — Configuration file parser.

Source code: [Lib/configparser.py](https://github.com/python/cpython/tree/3.15/Lib/configparser.py)

This module provides the ConfigParser class which implements a basic configuration language which provides a structure similar to what’s found in Microsoft Windows INI files. You can use this to write Python programs which can be customized by end users easily.

Note

This library does not interpret or write the value-type prefixes used in the Windows Registry extended version of INI syntax.

Warning

Be cautious when parsing data from untrusted sources. A malicious INI file may cause the decoder to consume considerable CPU and memory resources. Limiting the size of data to be parsed is recommended.

See also  Module [tomllib](https://docs.python.org/3/library/tomllib.html#module-tomllib)

TOML is a well-specified format for application configuration files. It is specifically designed to be an improved version of INI.  Module [shlex](https://docs.python.org/3/library/shlex.html#module-shlex)

Support for creating Unix shell-like mini-languages which can also be used for application configuration files.  Module [json](by-subject/python/3/python-3-library-json.md)

The json module implements a subset of JavaScript syntax which is sometimes used for configuration, but does not support comments.

## Quick Start

Let’s take a very basic configuration file that looks like this:

```
[DEFAULT]
ServerAliveInterval = 45
Compression = yes
CompressionLevel = 9
ForwardX11 = yes

[forge.example]
User = hg

[topsecret.server.example]
Port = 50022
ForwardX11 = no

```

The structure of INI files is described in the following section. Essentially, the file consists of sections, each of which contains keys with values. configparser classes can read and write such files. Let’s start by creating the above configuration file programmatically.

```
>>> import configparser
>>> config = configparser.ConfigParser()
>>> config['DEFAULT'] = {'ServerAliveInterval': '45',
...                      'Compression': 'yes',
...                      'CompressionLevel': '9'}
>>> config['forge.example'] = {}
>>> config['forge.example']['User'] = 'hg'
>>> config['topsecret.server.example'] = {}
>>> topsecret = config['topsecret.server.example']
>>> topsecret['Port'] = '50022'     # mutates the parser
>>> topsecret['ForwardX11'] = 'no'  # same here
>>> config['DEFAULT']['ForwardX11'] = 'yes'
>>> with open('example.ini', 'w') as configfile:
...   config.write(configfile)
...

```

As you can see, we can treat a config parser much like a dictionary. There are differences, outlined later, but the behavior is very close to what you would expect from a dictionary.

Now that we have created and saved a configuration file, let’s read it back and explore the data it holds.
