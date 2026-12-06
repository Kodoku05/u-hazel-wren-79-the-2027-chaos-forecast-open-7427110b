import os
from pathlib import Path


line = "By June 2027, the pharmacy tapes prices over prices—insulin $612 today—and the cashier whispers, 'Buy two. Friday costs more.'"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line, encoding="utf-8")
