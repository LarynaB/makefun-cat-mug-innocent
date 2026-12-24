import argparse
from pathlib import Path
import shutil

MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def write_entry(dst: Path) -> int:
    src = Path(__file__).resolve().parent / "entry.png"
    data = src.read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise ValueError(f"{src} is not a valid PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{src} exceeds {MAX_BYTES} bytes ({len(data)})")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    return len(data)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write entry.png to /output/entry.png")
    parser.add_argument("--output", type=Path, default=Path("/output/entry.png"))
    args = parser.parse_args()
    size = write_entry(args.output)
    print(f"Wrote {args.output} ({size} bytes)")


if __name__ == "__main__":
    main()
