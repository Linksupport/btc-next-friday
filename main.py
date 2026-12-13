import os

FINAL_LINE = "BTC hits $50,450 on Dec 18 as U.S. spot ETF inflows snap their multi-week redemption streak and absorb post-flush supply."


def main() -> None:
    line = FINAL_LINE + "\n"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    wrote = False
    for directory in ("/output", os.path.join(script_dir, "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(line)
            wrote = True
            break
        except OSError:
            continue
    print(line, end="")
    if not wrote:
        print("warning: could not write entry.txt to /output or local output/", file=os.sys.stderr)


if __name__ == "__main__":
    main()
