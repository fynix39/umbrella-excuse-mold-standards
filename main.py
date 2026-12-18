import os

LINE = "You left me soaking in the corner for three days; I grew mold, a spine, and standards."


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to /output when it is
    # unset or blank so the judged file always lands where it is read.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
