#!/usr/bin/env python3
"""Cerita pendek terbaik untuk animasi AI.

Writes one complete Indonesian short story to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
No network, no input files: the story lives here as a constant.
"""

import os
import sys

STORY = (
    "Rabu pukul dua pagi, mesin nomor tiga berhenti dan Lina tahu tas biru itu datang lagi. "
    "Di dalamnya: kaus kecil, celana pendek, dan sweter merah yang setiap minggu terasa sedikit lebih sempit. "
    "Anak itu tumbuh, pikir Lina, dan ia melipat sweter itu paling rapi, paling akhir, "
    "seakan melipat minggu-minggu yang lewat. "
    "Ibunya membayar sambil menatap layar, tak pernah menoleh. "
    "Suatu Rabu, tas itu tak datang. Rabu berikutnya juga tidak. "
    "Lina mencuci sweter merah yang tertinggal dan menggantungnya di tali jemuran, dekat jendela, "
    "supaya kalau anak itu lewat, ia melihatnya. "
    "Tiga minggu kemudian tas biru itu kembali, tanpa sweter merah. "
    "Di dalamnya, selembar kertas: gambar seorang anak memakai sweter merah yang kini pas di badan, "
    'dengan tulisan miring, "Terima kasih sudah melipat bajuku. Sekarang aku yang melipat sendiri." '
    "Lina menempelkan gambar itu di atas mesin nomor tiga, dan sejak malam itu ia melipat sambil tersenyum."
)


def main() -> int:
    # The gate: /output/entry.txt must be UTF-8 text of 1-1000 chars,
    # not only whitespace. Fail loudly instead of writing bad output.
    text = STORY
    if not (1 <= len(text) <= 1000):
        print(f"error: story is {len(text)} characters, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: story is only whitespace", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: story is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(out_path, 0o644)
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
