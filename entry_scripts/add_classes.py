from pathlib import Path

src = Path("classes.txt")
out_dir = Path("../content/posts")
out_dir.mkdir(parents=True, exist_ok=True)

for line in src.read_text().splitlines():
    line = line.strip()
    if not line or " - " not in line:
        continue

    code, description = line.split(" - ", 1)
    code = code.strip()
    description = description.strip()

    # ASTR 1210 -> ASTR1210.md
    filename = code.replace(" ", "") + ".md"
    path = out_dir / filename

    if path.exists():
        continue

    path.write_text(f"""---
title: {code}
description: {description}
---
""")
    print(f"created {path}")
