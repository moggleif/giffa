"""Krav: K41 och K43 i KRAV.md, beslut 0023. Test: tests/test_arendeindex.py.

`arenden.json`: alla ärenden som data, för en AI eller ett skript. Fälten
följer ärendets fil (bevakning/README.md); stegen står med sina nycklar
därifrån, och föreningarna följer av orterna.
"""

import json

from webbplats.arende import Arende, Handelse
from webbplats.mall import Sajt


def arendeindex(sajt: Sajt, arenden: list[Arende]) -> str:
    index = {"byggd": sajt.byggd.isoformat(), "arenden": [arende(sajt, a) for a in arenden]}
    return json.dumps(index, ensure_ascii=False, separators=(",", ":"))


def arende(sajt: Sajt, a: Arende) -> dict:
    return {
        **a.falt,
        "orter": a.orter,
        "foreningar": [namn for namn, orter in sajt.foreningar.items() if set(orter) & set(a.orter)],
        "kallas": list(a.kallas),
        "sida": a.sida,
        "fil": f"{sajt.repo}/blob/main/{a.fil}",
        "ingress": a.ingress,
        "forslaget": [{"text": p.text, "kalla": p.kalla, "lank": p.lank} for p in a.forslaget],
        "siffror": [{"ar": v.ar, "matt": v.matt, "varde": v.tal, "enhet": v.enhet, "kalla": v.kalla,
                     "lank": v.lank, "anmarkning": v.anmarkning} for v in a.siffror],
        "handelser": [handelse(h) for h in a.handelser],
        "tycka_till": [handelse(h) for h in a.tillfallen],
        "media": [{"datum": m.datum.isoformat(), "rubrik": m.rubrik, "lank": m.lank, "tidning": m.var}
                  for m in a.media],
    }


def handelse(h: Handelse) -> dict:
    return {
        "datum": h.datum.isoformat(),
        "steg": h.steg,
        "text": h.text,
        "kalla": h.kalla,
        "lank": h.lank,
        "handlingar": [{"namn": namn, "lank": lank} for namn, lank in h.handlingar],
    }
