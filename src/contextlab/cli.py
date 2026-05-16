"""Command-line interface for contextlab."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .pack import build_pack

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="contextlab", description="Assemble prompt-ready context packs from files.")
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--budget", type=int, default=4000)
    parser.add_argument("--json", action="store_true")
    return parser

def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        pack = build_pack(args.files, args.budget)
    except OSError as exc:
        print(f"contextlab: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps({"tokens": pack.tokens, "budget": pack.budget, "files": [item.path for item in pack.items]}, indent=2))
    else:
        print(pack.render(), end="")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
