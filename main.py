import os

ENTRY = (
    "BTC closes Friday, Dec 11 at $52,315: today's 13:30 UTC November CPI "
    "prints -0.1% m/m, clearing the $51,570 realized price and triggering "
    "a short squeeze."
)


def main():
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.endswith(".") and "$52,315" in ENTRY and "$51,570" in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
