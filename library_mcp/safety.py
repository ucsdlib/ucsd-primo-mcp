import html
import re
from typing import overload

MAX_FIELD_CHARS = 300
_CONTROL_CHARS = re.compile(r"[\x00-\x1f\x7f]")

_FIELDS = "any|title|creator|genre|sub|isbn|issn|holding_call_number"
_PRECISIONS = "contains|exact|begins_with|equals"
_CLAUSE = rf"(?:{_FIELDS}),(?:{_PRECISIONS}),[^,;]+"
# One clause, then up to 3 more joined as ",AND;" / ",OR;" / ",NOT;"
_STRUCTURED = re.compile(rf"{_CLAUSE}(?:,(?:AND|OR|NOT);{_CLAUSE}){{0,3}}")


def clean_query(text: str) -> str:
    """Make user search words safe for Primo's q=field,precision,value format."""
    text = _CONTROL_CHARS.sub(" ", text)
    text = text.replace(",", " ").replace(";", " ")
    return " ".join(text.split())[:200]


def build_primo_query(text: str) -> str:
    """Return Primo's q value: a validated field query as-is, else a plain keyword search."""
    text = " ".join(_CONTROL_CHARS.sub(" ", text).split())[:200]
    if _STRUCTURED.fullmatch(text):
        return text
    return f"any,contains,{clean_query(text)}"


@overload
def tidy(text: str, limit=MAX_FIELD_CHARS) -> str: ...
@overload
def tidy(text: None, limit=MAX_FIELD_CHARS) -> None: ...
def tidy(text: str | None, limit=MAX_FIELD_CHARS) -> str | None:
    """Trim and shorten untrusted metadata before it reaches the AI."""
    if text is None:
        return None
    text = " ".join(_CONTROL_CHARS.sub(" ", text).split())
    return text[:limit]


def plain_text(text: str, limit: int = 500) -> str:
    """Turn HTML-ish library text into short plain text: no tags, no email addresses."""
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[email removed]", text)
    text = " ".join(_CONTROL_CHARS.sub(" ", text).split())
    return text[:limit]
