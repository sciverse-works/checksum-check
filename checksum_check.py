"""Calculate or verify a file's SHA-256 checksum."""

import argparse
import hashlib
from pathlib import Path
import re
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--expected", help="expected SHA-256 as 64 hexadecimal characters")
    args = parser.parse_args()
    if args.expected is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expected):
        parser.error("--expected must contain exactly 64 hexadecimal characters")

    checksum = hashlib.sha256()
    try:
        with args.file.open("rb") as source:
            while chunk := source.read(1024 * 1024):
                checksum.update(chunk)
    except OSError as error:
        parser.error(str(error))

    actual = checksum.hexdigest()
    print(actual)
    if args.expected is not None and actual != args.expected.lower():
        print("SHA-256 mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
