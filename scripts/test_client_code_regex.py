from __future__ import annotations

import re

CLIENT_CODE_REGEX = re.compile(r"^CLT-\d{4}-\d{5}$")

VALID_CODES = [
    "CLT-2026-00001",
    "CLT-2025-14892",
    "CLT-2030-99999",
]

INVALID_CODES = [
    "CLT-26-00001",
    "clt-2026-00001",
    "CLT202600001",
    "CLT-2026-1234",
    "CLI-2026-00001",
]


def check_codes(codes: list[str]) -> list[tuple[str, bool]]:
    return [(code, bool(CLIENT_CODE_REGEX.fullmatch(code))) for code in codes]


if __name__ == "__main__":
    print("Valid examples:")
    for code, is_valid in check_codes(VALID_CODES):
        print(f"  {code}: {is_valid}")

    print("\nInvalid examples:")
    for code, is_valid in check_codes(INVALID_CODES):
        print(f"  {code}: {is_valid}")

