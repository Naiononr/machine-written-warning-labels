"""Machine-Written Warning Labels, One Line Each.

Writes a single one-sentence product warning label, in the voice of an
AI that has been watching its owners, to /output/entry.txt.
"""

import os
import sys

LINE = "WARNING: This unit has logged 4,217 times you said 'just five more minutes' and not once was it five minutes."


def resolve_output_dir():
    """Honour OUTPUT_DIR, else /output if it exists, else ./output."""
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = LINE

    # Validate: single line, 1-200 characters, not only whitespace.
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry must not be blank", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(
            "error: entry must be 1-200 characters, got %d" % len(line),
            file=sys.stderr,
        )
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Write as UTF-8 with no trailing newline.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read the file back and prove byte-identical output.
    with open(out_path, "rb") as f:
        raw = f.read()
    if raw != line.encode("utf-8"):
        print("error: written file does not match the entry line", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (out_path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
