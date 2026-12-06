#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one complete short story (in Indonesian) to /output/entry.txt.
Deterministic: the story is a fixed string literal, no network access,
no model calls, no randomness, no time dependence. Running the program
twice produces byte-identical output.
"""

import os

STORY = (
    "Setiap sore, Pak Arman duduk di ujung dermaga tua dengan kamera tuanya. "
    "Orang-orang antre difoto: pasangan pengantin, anak-anak ulang tahun, "
    "nelayan dengan tangkapan terbesarnya. Pak Arman selalu tersenyum di balik "
    "lensa, tapi tak satu pun foto itu berisi dirinya.\n\n"
    "Suatu sore, dermaga akan dibongkar besok. Pak Arman memotret laut untuk "
    "terakhir kalinya, lalu mengemasi kameranya.\n\n"
    "\"Pak, boleh aku yang memotret Bapak?\" Seorang gadis kecil mengangkat "
    "kamera itu dengan kedua tangan.\n\n"
    "Pak Arman tertawa, lalu duduk di bangku kayu, menghadap laut. Klik. "
    "Foto meluncur keluar.\n\n"
    "Ia menunggu gambarnya muncul. Wajahnya tampak\u2014tapi di belakangnya, "
    "berjejer puluhan orang yang pernah ia foto: pengantin itu, anak-anak "
    "itu, nelayan itu. Semuanya melambai.\n\n"
    "Untuk pertama kalinya, Pak Arman menangis di depan kameranya sendiri."
)


def main() -> None:
    # Mirror the competition gate: the story must be UTF-8 text of 1 to
    # 1000 characters, not only white space. Fail loudly instead of
    # writing an entry the gate would refuse.
    if not (1 <= len(STORY) <= 1000):
        raise SystemExit(f"story is {len(STORY)} characters, must be 1-1000")
    if not STORY.strip():
        raise SystemExit("story is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
