---
title: "datetime — Basic date and time types: Technical detail (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: Technical detail (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-27.md
  - by-subject/python/3/python-3-library-datetime-29.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: Technical detail (cont. 1).

## Technical detail (cont. 1)

For time objects, the format codes for year, month, and day should not be used, as time objects have no such values. If they’re used anyway, 1900 is substituted for the year, and 1 for the month and day.

For date objects, the format codes for hours, minutes, seconds, and microseconds should not be used, as date objects have no such values. If they’re used anyway, 0 is substituted for them.

For the same reason, handling of format strings containing Unicode code points that can’t be represented in the charset of the current locale is also platform-dependent. On some platforms such code points are preserved intact in the output, while on others strftime may raise [UnicodeError](https://docs.python.org/3/builtins/exceptions.html#UnicodeError) or return an empty string instead.

Notes:
1. This format code is currently unsupported by strptime().
1. Because the format depends on the current locale, care should be taken when making assumptions about the output value. Field orderings will vary (for example, “month/day/year” versus “day/month/year”), and the output may contain non-ASCII characters.
1. The strptime() method can parse years in the full [1, 9999] range, but years < 1000 must be zero-filled to 4-digit width.

Changed in version 3.2: In previous versions, strftime() method was restricted to years >= 1900.

## Technical detail (cont. 2)

Changed in version 3.3: In version 3.2, strftime() method was restricted to years >= 1000.
1. When used with the strptime() method, the %p directive only affects the output hour field if the %I directive is used to parse the hour.
1. Unlike the [time](https://docs.python.org/3/library/time.html#module-time) module, the datetime module does not support leap seconds.
1. When used with the strptime() method, the %f directive accepts from one to six digits and zero pads on the right. %f is an extension to the set of format characters in the C standard (but implemented separately in datetime objects, and therefore always available).
1. For a naive object, the %z, %:z and %Z format codes are replaced by empty strings.

For an aware object:  %z

utcoffset() is transformed into a string of the form ±HHMM[SS[.ffffff] ], where HH is a 2-digit string giving the number of UTC offset hours, MM is a 2-digit string giving the number of UTC offset minutes, SS is a 2-digit string giving the number of UTC offset seconds and ffffff is a 6-digit string giving the number of UTC offset microseconds. The ffffff part is omitted when the offset is a whole number of seconds and both the ffffff and the SS part is omitted when the offset is a whole number of minutes. For example, if utcoffset() returns timedelta(hours=-3, minutes=-30), %z is replaced with the string '-0330'.

Changed in version 3.7: The UTC offset is not restricted to a whole number of minutes.

Changed in version 3.7: When the %z directive is provided to the strptime() method, the UTC offsets can have a colon as a separator between hours, minutes and seconds. For example, both '+010000' and '+01:00:00' will be parsed as an offset of one hour. In addition, providing 'Z' is identical to '+00:00'.   %:z
