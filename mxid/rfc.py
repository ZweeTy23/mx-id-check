"""RFC validation for personas fisicas (13 chars) and morales (12 chars)."""
import re
from datetime import date

_DICT = {c: i for i, c in enumerate("0123456789ABCDEFGHIJKLMN&OPQRSTUVWXYZ")}
_DICT[" "] = 37
_DICT["Ñ"] = 38
_FISICA = re.compile(r"^[A-ZÑ&]{4}(\d{2})(\d{2})(\d{2})[0-9A-Z]{2}[0-9A]$")
_MORAL = re.compile(r"^[A-ZÑ&]{3}(\d{2})(\d{2})(\d{2})[0-9A-Z]{2}[0-9A]$")
_GENERIC = {"XAXX010101000", "XEXX010101000"}


def check_digit(body: str) -> str:
    padded = body.rjust(12) if len(body) < 12 else body
    total = sum(_DICT[c] * (13 - i) for i, c in enumerate(padded))
    r = 11 - total % 11
    return "0" if r == 11 else "A" if r == 10 else str(r)


def _valid_date(yy: int, mm: int, dd: int) -> bool:
    # RFC has two-digit years: accept either century.
    for century in (1900, 2000):
        try:
            date(century + yy, mm, dd)
            return True
        except ValueError:
            continue
    return False


def validate_rfc(value: str) -> dict:
    """Return {"valid": bool, "type": str|None, "errors": [str]} for an RFC."""
    rfc = (value or "").strip().upper()
    if rfc in _GENERIC:
        return {"valid": True, "type": "generico", "errors": []}
    if _FISICA.match(rfc):
        kind, m = "fisica", _FISICA.match(rfc)
    elif _MORAL.match(rfc):
        kind, m = "moral", _MORAL.match(rfc)
    else:
        return {"valid": False, "type": None, "errors": ["formato invalido"]}
    errors = []
    if not _valid_date(*(int(g) for g in m.groups())):
        errors.append("fecha invalida")
    if check_digit(rfc[:-1]) != rfc[-1]:
        errors.append("digito verificador incorrecto")
    return {"valid": not errors, "type": kind, "errors": errors}
