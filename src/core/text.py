"""
Links and emphasis in text written in the admin.

The text fields are plain text, and stay plain text: no HTML is ever taken from them. Four
things are recognised when a page is rendered:

- a bare address, `https://example.com/page` or `www.example.com`, which shows as written;
- `[the words to show](https://example.com/page)`, which shows the words;
- `**words**`, shown bold;
- `*words*`, shown in italics.

Emphasis has to open and close on one line, with the asterisks touching the words, so a
lone asterisk or `2 * 3` is left as typed.

A link target may be an http or https address, a `mailto:` address, or a path on this site
starting with `/`. Anything else in square brackets is left exactly as typed. Line breaks
become `<br>`, as `linebreaksbr` did before, so existing text renders as it always has.
"""

import re

from django.utils.html import format_html, urlize
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _

LINK = re.compile(
    r"\[(?P<label>[^\[\]\n]+)\]\((?P<url>https?://[^\s()]+|mailto:[^\s()]+|/[^\s()]*)\)"
)

# Asterisks hugging the words, on one line, and not in the middle of a word or an address.
BOLD = re.compile(r"(?<![\w*/])\*\*(?=\S)([^\n]+?)(?<=[^\s*])\*\*(?![\w*])")
ITALIC = re.compile(r"(?<![\w*/])\*(?=[^\s*])([^\n*]+?)(?<=[^\s*])\*(?![\w*])")

# Emphasis is swapped for these while the text is escaped and linked, and for tags at the
# very end. They are control characters, removed from the input first, so nothing typed
# can produce one.
_MARKS = {"\x01": "<strong>", "\x02": "</strong>", "\x03": "<em>", "\x04": "</em>"}
_STRIP_MARKS = str.maketrans("", "", "".join(_MARKS))

# A bare address longer than this is shown shortened; the link still goes to all of it.
SHOWN_URL_LENGTH = 60


def render_text(value):
    """The text as HTML, with its links, emphasis and line breaks."""
    text = str(value or "").replace("\r\n", "\n").translate(_STRIP_MARKS)
    text = BOLD.sub("\x01\\1\x02", text)
    text = ITALIC.sub("\x03\\1\x04", text)
    parts, position = [], 0
    for match in LINK.finditer(text):
        parts.append(_bare(text[position : match.start()]))
        parts.append(format_html('<a href="{}">{}</a>', match["url"], match["label"]))
        position = match.end()
    parts.append(_bare(text[position:]))
    html = "".join(parts).replace("\n", "<br>")
    for mark, tag in _MARKS.items():
        html = html.replace(mark, tag)
    return mark_safe(html)


def plain_text(value):
    """The text with link and emphasis syntax reduced to the words, for page descriptions."""
    text = LINK.sub(lambda match: match["label"], str(value or ""))
    return ITALIC.sub(r"\1", BOLD.sub(r"\1", text))


def _bare(segment):
    # Escapes everything, then links any bare address. Never given the link syntax above.
    return urlize(segment, trim_url_limit=SHOWN_URL_LENGTH, nofollow=False, autoescape=True)


# Shown under each text field that supports links and emphasis, in the admin.
LINK_HELP = _(
    "Web addresses become links by themselves. To make words a link, write "
    "[the words](https://address). **Bold** and *italic* are written with asterisks."
)
