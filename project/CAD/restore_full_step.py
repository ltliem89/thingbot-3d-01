#!/usr/bin/env python3
"""Khôi phục 2 file STEP toàn robot từ bản gzip+base64 trong repo."""
from pathlib import Path
import base64, gzip, hashlib

EXPECTED = {
    "FULL_R4_ACTIVE.step": "869badb7934c4139b92d3221b96f1bb75cf45f5ffd8acb2633f0e3ba2d565b16",
    "FULL_R4_STOWED.step": "7b1cf50ccdf4c5e13695cd084ce691f1cd36e738182d152a4d8a5d83e6e8f84c",
}

def main():
    here = Path(__file__).resolve().parent
    for name, expected in EXPECTED.items():
        data = gzip.decompress(base64.b64decode((here / (name + ".gz.b64")).read_bytes()))
        actual = hashlib.sha256(data).hexdigest()
        if actual != expected:
            raise SystemExit(f"SHA-256 không khớp {name}: {actual} != {expected}")
        (here / name).write_bytes(data)
        print(name, len(data), actual)

if __name__ == "__main__":
    main()
