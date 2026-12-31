"""Write and verify the bus-drove-past-your-stop excuse."""

import hashlib, os, sys
from pathlib import Path

LOCKED_TEXT = (
    "You were waving at me while I was checking the back of my own head "
    "in the flat side of my wing mirror; the 42 calls that vain, I call it thorough."
)
MIN_CHARS, MAX_CHARS, BYTE_LEN = 1, 280, 146
SHA256 = "a532f016200ba10208db5085495c212d89382ea5c65e06c9bc8ef99b0b18d3e1"


def out_path() -> Path:
    """Return $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(d) if d else Path("/output")) / "entry.txt"


def check_gate(text: str) -> None:
    """Enforce non-blank, single-line text within 1..280 chars."""
    if not text or text.strip() != text or "\n" in text or "\r" in text or len(text.splitlines()) != 1 or not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("gate failed")


def check_bytes(data: bytes, stage: str) -> None:
    """Enforce no trailing newline, 146-byte length, and SHA-256."""
    if data.endswith((b"\n", b"\r")) or len(data) != BYTE_LEN or hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError(f"{stage} check failed")


def main() -> int:
    """Validate, write raw UTF-8 entry.txt, and verify on disk."""
    try:
        dest = out_path()
        check_gate(LOCKED_TEXT)
        raw = LOCKED_TEXT.encode("utf-8")
        check_bytes(raw, "pre")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        disk = dest.read_bytes()
        if disk != raw:
            raise ValueError("disk mismatch")
        check_bytes(disk, "post")
        check_gate(disk.decode("utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"ok: {dest} ({len(disk)} bytes, sha256={SHA256})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
