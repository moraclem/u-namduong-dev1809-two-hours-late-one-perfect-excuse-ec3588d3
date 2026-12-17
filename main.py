#!/usr/bin/env python3
"""Write one late-for-work excuse text to /output/entry.txt.

The scene: a worker wakes at 9:02, two hours late, irons his shirt
while still wearing it in the panic, and texts his boss with the
warm rectangle now printed on his chest as proof.
"""

from pathlib import Path

LINE = (
    "Boss, sorry — woke 9:02, ironed my shirt while still wearing it, "
    "now there's a warm rectangle on my chest. Two hours late, running!"
)


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)} words={len(LINE.split())} path={path}")


if __name__ == "__main__":
    main()
