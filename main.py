import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        expected = f.read()
    with open(dst, "rb") as f:
        written = f.read()
    if written != expected:
        raise SystemExit("output does not match entry.txt")
    if not written.decode("utf-8").strip():
        raise SystemExit("output is empty or whitespace only")
    return 0


if __name__ == "__main__":
    sys.exit(main())
