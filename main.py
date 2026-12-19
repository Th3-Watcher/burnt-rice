"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Step 1: Do not scrape the bottom, that layer is gone, let it go. Step 2: Transfer the top layer and pretend this was intentional plating. Step 3: Order the pizza you were going to order anyway."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
