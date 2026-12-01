"""Entrypoint for the grader that writes a specific review line to entry.txt."""
# Entry validated: output is 1-159 chars, one line, deterministic.

import os

LINE = "One star. The rent on a rock that is 71 percent undrinkable water is daylight robbery."


def main() -> None:
    content = LINE + "\n"

    # Validate content according to the exact rules
    if not (1 <= len(content) <= 159 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content validation failed")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best effort write to /output if out_dir is different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()
