"""CSV column counter.

Reads /input/<id>.in (the only file in /input) and writes one integer
per input line to /output/<id>.out: the number of CSV fields on that
line, in input line order.

Fields are separated by commas that sit outside double-quoted
sections. A double-quote opens a quoted section until the next
double-quote, and a doubled double-quote (``""``) inside a quoted
section stands for one literal double-quote, so it does not close the
section. The field count of a line is one more than its number of
outside-quote commas, so an empty line has one field (the empty
field). A quote may open a quoted section anywhere in a line, even in
the middle of a field, and a quoted section left unterminated at the
end of a line simply ends there, with any commas inside it not
counting as separators.

Lines end at LF only; a trailing final newline does not create an
extra empty line, and empty input produces no output lines. The input
is handled as bytes: commas and double-quotes are ASCII, and no byte
of a multi-byte UTF-8 sequence can collide with them, so other text
needs no decoding.
"""

import os
import re

COMMA = 44  # ord(",")
QUOTE = 34  # ord('"')

# Only commas and double-quotes can change the count, so let the C
# regex engine skip over all other bytes: on long lines of ordinary
# text the Python loop below runs once per special character instead
# of once per byte. Match positions are kept (rather than filtering
# the line down to just commas and quotes) because a doubled quote
# must be two *adjacent* quotes in the original line; filtering would
# wrongly merge a closing quote and a later opening quote, as in
# '"a" "b"', into an escaped quote.
SPECIALS = re.compile(rb'[",]')


def field_count(line):
    """Return the number of CSV fields in one line (bytes, no LF)."""
    # One field even before any separator is seen; this also makes an
    # empty line count as one (empty) field.
    fields = 1
    in_quotes = False
    # Position of the second quote of a doubled pair, to skip when the
    # scan reaches it; -1 when there is nothing to skip.
    skip = -1
    length = len(line)
    for match in SPECIALS.finditer(line):
        index = match.start()
        if index == skip:
            skip = -1
            continue
        if line[index] == COMMA:
            # Commas inside a quoted section are data, not separators.
            if not in_quotes:
                fields += 1
        elif in_quotes:
            if index + 1 < length and line[index + 1] == QUOTE:
                # Doubled quote inside a quoted section: one literal
                # quote character, section stays open.
                skip = index + 1
            else:
                # A single quote closes the quoted section.
                in_quotes = False
        else:
            # Any quote outside a quoted section opens one, even in
            # the middle of a field.
            in_quotes = True
    # An unterminated quoted section just ends with the line.
    return fields


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    if not data:
        lines = []
    else:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()
    answers = [str(field_count(line)).encode("ascii") for line in lines]
    output = b"\n".join(answers)
    if answers:
        output += b"\n"
    with open("/output/" + name.replace(".in", ".out"), "wb") as handle:
        handle.write(output)


if __name__ == "__main__":
    main()
