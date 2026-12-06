"""One Line, One Excuse — make.fun entry.

Writes one funny, believable sentence explaining why a game studio
delayed its biggest game yet again, to ``entry.txt`` inside the output
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``output``).

The file is UTF-8, a single line, 1-200 characters, with no trailing
newline. The write is atomic: a temporary file in the same directory
is fsynced, chmodded to 0644, then renamed over the target, and the
result is verified by reading it back.
"""

import os
import stat
import sys

LINE = (
    "We delayed our biggest game again because the ratings board gave "
    "our unfinished game an 18+ rating for violence against deadlines, "
    "and appealing it takes six months."
)


def check_line(line):
    """Enforce the bounty gate: 1-200 chars, one line, no padding."""
    if not line or line.strip() != line:
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation anywhere in the line.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "!" in line or "?" in line:
        raise ValueError("line must be exactly one sentence")


def write_entry(line, out_dir):
    """Atomically write *line* to ``entry.txt`` in *out_dir*."""
    check_line(line)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    data = line.encode("utf-8")
    with open(tmp, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    info = os.stat(target)
    mode = stat.S_IMODE(info.st_mode)
    if mode != 0o644:
        raise RuntimeError("entry.txt mode is %o, expected 0644" % mode)
    if info.st_size != len(data):
        raise RuntimeError(
            "entry.txt is %d bytes, expected %d" % (info.st_size, len(data))
        )
    with open(target, "rb") as handle:
        if handle.read() != data:
            raise RuntimeError("entry.txt bytes do not match the line")
    return target


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    try:
        target = write_entry(LINE, out_dir)
    except (ValueError, OSError, RuntimeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (target, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
