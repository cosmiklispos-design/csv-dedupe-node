"""Write the CSV dedupe Node program (main.mjs) to /output/entry.txt."""

from pathlib import Path

ENTRY = "// Fastest CSV dedupe in Node: header once, first occurrence kept.\nimport { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';\n\nconst name = readdirSync('/input').find((f) => f.endsWith('.in'));\nconst lines = readFileSync('/input/' + name, 'utf8').split('\\n');\nif (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line\n\n// One pass, one Set lookup per row: rows are compared as whole lines,\n// so quoted commas and spacing stay exactly as written. The header is\n// seeded into the output untouched and never treated as a data row.\nconst seen = new Set();\nconst out = [lines[0]];\nfor (let i = 1; i < lines.length; i++) {\n  const row = lines[i];\n  const size = seen.size;\n  if (seen.add(row).size > size) out.push(row); // first occurrence only\n}\n\nmkdirSync('/output', { recursive: true });\nwriteFileSync('/output/' + name.slice(0, -3) + '.out', out.join('\\n') + '\\n');\n"


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.endswith("\n"):
        raise ValueError("entry must be 1-1000 characters ending in a newline")
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
