---
title: "sqlite3 — DB-API 2.0 interface for SQLite databases"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sqlite3.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sqlite3 — DB-API 2.0 interface for SQLite databases."
relates_to:
  - by-subject/python/3/python-3-library-sqlite3-2.md
---

# sqlite3 — DB-API 2.0 interface for SQLite databases

> Source: https://docs.python.org/3/library/sqlite3.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sqlite3 — DB-API 2.0 interface for SQLite databases.

Source code: [Lib/sqlite3/](https://github.com/python/cpython/tree/3.15/Lib/sqlite3/)

SQLite is a C library that provides a lightweight disk-based database that doesn’t require a separate server process and allows accessing the database using a nonstandard variant of the SQL query language. Some applications can use SQLite for internal data storage. It’s also possible to prototype an application using SQLite and then port the code to a larger database such as PostgreSQL or Oracle.

The sqlite3 module was written by Gerhard Häring. It provides an SQL interface compliant with the DB-API 2.0 specification described by [PEP 249](https://peps.python.org/pep-0249/), and requires the third-party [SQLite](https://sqlite.org/) library.

This is an [optional module](https://docs.python.org/3/glossary.html#term-optional-module). If it is missing from your copy of CPython, look for documentation from your distributor (that is, whoever provided Python to you). If you are the distributor, see [Requirements for optional modules](https://docs.python.org/3/using/configure.html#optional-module-requirements).

This document includes four main sections:
- Tutorial teaches how to use the sqlite3 module.
- Reference describes the classes and functions this module defines.
- How-to guides details how to handle specific tasks.
- Explanation provides in-depth background on transaction control.

See also  [https://www.sqlite.org](https://www.sqlite.org)

The SQLite web page; the documentation describes the syntax and the available data types for the supported SQL dialect.  [https://www.w3schools.com/sql/](https://www.w3schools.com/sql/)

Tutorial, reference and examples for learning SQL syntax.  [PEP 249](https://peps.python.org/pep-0249/) - Database API Specification 2.0

PEP written by Marc-André Lemburg.

## Tutorial

In this tutorial, you will create a database of Monty Python movies using basic sqlite3 functionality. It assumes a fundamental understanding of database concepts, including [cursors](https://en.wikipedia.org/wiki/Cursor_(databases)) and [transactions](https://en.wikipedia.org/wiki/Database_transaction).

First, we need to create a new database and open a database connection to allow sqlite3 to work with it. Call sqlite3.connect() to create a connection to the database tutorial.db in the current working directory, implicitly creating it if it does not exist:

```
import sqlite3
con = sqlite3.connect("tutorial.db")

```

The returned Connection object con represents the connection to the on-disk database.

In order to execute SQL statements and fetch results from SQL queries, we will need to use a database cursor. Call con.cursor() to create the Cursor:

```
cur = con.cursor()

```

Now that we’ve got a database connection and a cursor, we can create a database table movie with columns for title, release year, and review score. For simplicity, we can just use column names in the table declaration – thanks to the [flexible typing](https://www.sqlite.org/flextypegood.html) feature of SQLite, specifying the data types is optional. Execute the CREATE TABLE statement by calling cur.execute(...):

```
cur.execute("CREATE TABLE movie(title, year, score)")

```

We can verify that the new table has been created by querying the sqlite_master table built-in to SQLite, which should now contain an entry for the movie table definition (see [The Schema Table](https://www.sqlite.org/schematab.html) for details). Execute that query by calling cur.execute(...), assign the result to res, and call res.fetchone() to fetch the resulting row:
