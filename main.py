import os
from pathlib import Path

# A condolence casserole for a dead database: the courtesy is tiny,
# the disaster is not, and the night of restoring rows is on me.
line = (
    "I'm so sorry I deleted the production database. "
    "I've left a still-warm casserole by your door and cleared my night "
    "to restore every row from backup; please eat, I'll do the worrying."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(line + "\n", encoding="utf-8")
