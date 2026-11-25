---
title: "configparser — Configuration file parser: Mapping Protocol Access (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/configparser.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use configparser — Configuration file parser: Mapping Protocol Access (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-configparser.md
  - by-subject/python/3/python-3-library-configparser-4.md
  - by-subject/python/3/python-3-library-configparser-6.md
---

# configparser — Configuration file parser

> Source: https://docs.python.org/3/library/configparser.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use configparser — Configuration file parser: Mapping Protocol Access (cont. 1).

## Mapping Protocol Access (cont. 1)

- All sections include DEFAULTSECT values as well which means that .clear() on a section may not leave the section visibly empty. This is because default values cannot be deleted from the section (because technically they are not there). If they are overridden in the section, deleting causes the default value to be visible again. Trying to delete a default value causes a [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError).
- DEFAULTSECT cannot be removed from the parser:
  - trying to delete it raises [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError),
  - parser.clear() leaves it intact,
  - parser.popitem() never returns it.
- parser.get(section, option, **kwargs) - the second argument is not a fallback value. Note however that the section-level get() methods are compatible both with the mapping protocol and the classic configparser API.
- parser.items() is compatible with the mapping protocol (returns a list of section_name, section_proxy pairs including the DEFAULTSECT). However, this method can also be invoked with arguments: parser.items(section, raw, vars). The latter call returns a list of option, value pairs for a specified section, with all interpolations expanded (unless raw=True is provided).

The mapping protocol is implemented on top of the existing legacy API so that subclasses overriding the original interface still should have mappings working as expected.

## Customizing Parser Behaviour

There are nearly as many INI format variants as there are applications using it. configparser goes a long way to provide support for the largest sensible set of INI styles available. The default functionality is mainly dictated by historical background and it’s very likely that you will want to customize some of the features.

The most common way to change the way a specific config parser works is to use the __init__() options:
- defaults, default value: None

This option accepts a dictionary of key-value pairs which will be initially put in the DEFAULT section. This makes for an elegant way to support concise configuration files that don’t specify values which are the same as the documented default.

Hint: if you want to specify default values for a specific section, use read_dict() before you read the actual file.
- dict_type, default value: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)

This option has a major impact on how the mapping protocol will behave and how the written configuration files look. With the standard dictionary, every section is stored in the order they were added to the parser. Same goes for options within sections.

An alternative dictionary type can be used for example to sort sections and options on write-back.

Please note: there are ways to add a set of key-value pairs in a single operation. When you use a regular dictionary in those operations, the order of the keys will be ordered. For example:
