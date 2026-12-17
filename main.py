"""Leave one very polite line after a very large mistake."""

import os
from pathlib import Path

# Draft variants considered in this session (fresh, one comic engine each):
# 1. I deleted the production database — entirely my fault, and I'm so sorry. Please, take my chair and some tea while I rebuild it row by row, starting now.
# 2. Dear team, I have accidentally deleted production; please accept my sincerest apologies, a small bow, and my whole weekend restoring every table by hand.
# 3. I wiped prod — my mistake, I'm truly sorry. May I offer you this mint, my deepest bow, and myself on restore duty until the last row is home?
# 4. Please forgive me: I deleted the production database. No excuses — I'll fetch everyone tea, then rebuild it table by table, however long it takes.
# 5. I deleted prod, and I'm awfully sorry. Please take ticket No. 1 for apologies; I'll be restoring your data, politely and without pause, until it's back.
# 6. My sincere apologies — I accidentally deleted production. Please, sit; I'll bring biscuits and rebuild every table, starting with the one you miss most.
# 7. I have deleted the production database, entirely by my own hand, and I'm sorry. May I hold the door, pour the tea, and restore it row by row?
# 8. Sorry — I deleted prod. Please accept this handwritten note, my undivided attention, and a full restore, which I shall begin immediately and not leave.
# 9. I wiped production by mistake; I'm so sorry. Please, after you — I'll queue behind every lost row and bring each one back personally.
# 10. Dear all, I deleted the production database and I am mortified. Please take my seat, my snacks, and my next three nights; restoration starts now.
# 11. I deleted prod — please forgive me. I'll put the kettle on, lay out the good biscuits, and rebuild your database table by table, no excuses.
# 12. With deepest apologies: I accidentally deleted production. Please accept a bow, a brew, and my promise to restore every row before I rest.

MESSAGE = (
    "I deleted the production database — my fault entirely, and I'm so sorry. "
    "Please, take this mint and forgive me while I rebuild it row by row, "
    "starting with the table you miss most."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
