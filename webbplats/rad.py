"""Krav: K1 och K43 i KRAV.md. Test: tests/test_arende.py och tests/test_siffror.py.

En rad i ett av ärendets avsnitt: poster åtskilda med ` · ` och källan
som en Markdown-länk till https.
"""

import re

LANK = re.compile(r"\[([^\]]+)\]\((https://\S+)\)")


def poster(rad: str, minst: int, hogst: int | None = None) -> list[str]:
    delar = rad.removeprefix("- ").split(" · ")
    if not rad.startswith("- ") or not minst <= len(delar) <= (hogst or minst):
        raise ValueError(f"raden följer inte formatet: {rad}")
    return delar


def lank(text: str, rad: str) -> tuple[str, str]:
    if not (traff := LANK.fullmatch(text)):
        raise ValueError(f"källan är ingen https-länk: {rad}")
    return traff.group(1), traff.group(2)
