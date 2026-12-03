#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun one-line entry.

Writes a single witty one-line answer (<=140 chars) to /output/entry.txt.
Deterministic: same output on every run, no network, no secrets.
"""

import os

ENTRY = "Tidak \u2014 air mineral Rp3 ribu dan air keran gratis sama-sama H2O, bedanya yang satu bikin dompetmu yang kering."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
