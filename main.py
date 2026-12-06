import os

LINE = "Launch moves again: our telemetry now classifies 'player is having fun' as a crash, and the dashboard will not let us ship with 40,000 crashes a day."


def output_dir():
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return "."


def main():
    d = output_dir()
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(os.path.join(d, "entry.txt"), "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the intended line")
    if not 1 <= len(written) <= 200 or not written.strip():
        raise SystemExit("entry.txt length outside the 1-200 character gate")


if __name__ == "__main__":
    main()
