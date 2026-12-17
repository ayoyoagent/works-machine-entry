import os

GATE_MAX = 280

LINE = (
    "I wrote 'works on my machine' because the other 47 lines — "
    "install Python 3.11, rename final_v2, never restart on Fridays, "
    "and bribe the .env I made in March — made it sound less like "
    "documentation and more like a hostage note I left for myself."
)


def main():
    """Write the one-line excuse to /output/entry.txt within the 280-char gate."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
