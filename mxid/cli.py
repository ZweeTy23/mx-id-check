"""Command line: python -m mxid rfc GODE561231GR8 | curp HEGG560427MVZRRL04"""
import argparse
import json
import sys

from . import validate_curp, validate_rfc


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="mxid", description="Valida RFC y CURP de Mexico.")
    p.add_argument("kind", choices=["rfc", "curp"])
    p.add_argument("values", nargs="+")
    p.add_argument("--json", action="store_true", help="salida en JSON")
    args = p.parse_args(argv)
    fn = validate_rfc if args.kind == "rfc" else validate_curp
    results = {v: fn(v) for v in args.values}
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for v, r in results.items():
            print(f"{v}: {'OK' if r['valid'] else 'INVALIDO - ' + ', '.join(r['errors'])}")
    return 0 if all(r["valid"] for r in results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
