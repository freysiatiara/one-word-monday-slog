"""One Word Monday entry: write the single word "Slog" to the output file.

The word is the whole entry: Monday as a long, heavy trudge through the
week's first day. Nothing else is written, and the file carries no
trailing newline, so the entry is exactly four bytes.
"""

import os

WORD = "Slog"


def resolve_output_path():
    """Pick where entry.txt goes, in the order the bounty contract sets."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    output = resolve_output_path()
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(output, 0o644)
    # Read-back guard: the bytes on disk must be exactly the entry word.
    with open(output, "rb") as handle:
        written = handle.read()
    if written != b"Slog" or not 1 <= len(written) <= 16:
        raise SystemExit("entry guard failed: output is not exactly b'Slog'")


if __name__ == "__main__":
    main()
