"""CURP validation: structure, date, state code and check digit."""
import re
from datetime import date

_DICT = "0123456789ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
_PATTERN = re.compile(
    r"^[A-Z][AEIOUX][A-Z]{2}(\d{2})(\d{2})(\d{2})[HMX]"
    r"(AS|BC|BS|CC|CL|CM|CS|CH|DF|DG|GT|GR|HG|JC|MC|MN|MS|NT|NL|OC|PL|QT|QR|SP|SL|SR|TC|TS|TL|VZ|YN|ZS|NE)"
    r"[B-DF-HJ-NP-TV-Z]{3}[0-9A-Z]\d$"
)


def check_digit(first17: str) -> str:
    total = sum(_DICT.index(c) * (18 - i) for i, c in enumerate(first17))
    return str((10 - total % 10) % 10)


def _valid_date(yy: int, mm: int, dd: int, marker: str) -> bool:
    # Position 17 is a digit for people born before 2000, a letter after.
    year = (2000 if marker.isalpha() else 1900) + yy
    try:
        date(year, mm, dd)
    except ValueError:
        return False
    return True


def validate_curp(value: str) -> dict:
    """Return {"valid": bool, "errors": [str]} for a CURP."""
    curp = (value or "").strip().upper()
    errors = []
    m = _PATTERN.match(curp)
    if not m:
        errors.append("formato invalido")
        return {"valid": False, "errors": errors}
    yy, mm, dd = (int(g) for g in m.groups()[:3])
    if not _valid_date(yy, mm, dd, curp[16]):
        errors.append("fecha de nacimiento invalida")
    if check_digit(curp[:17]) != curp[17]:
        errors.append("digito verificador incorrecto")
    return {"valid": not errors, "errors": errors}

