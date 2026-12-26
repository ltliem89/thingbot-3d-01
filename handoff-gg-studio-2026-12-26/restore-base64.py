#!/usr/bin/env python3
"""Restore ZIP files stored as .zip.b64 in this handoff package."""
from __future__ import annotations

import base64
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = {
    "04-coupon/COUPON-STEP.tgz": "ed04aae39989a5600b57ccd8b2f5e436e0a65ca949581812d52f20797180c987",
    "06-san-pham-doi/P17D_SPRINT_CO_KHI_20261226_TEST_ONLY.zip": "1409ef0f6b1ed5249dd23124cc33fa495c388d3ce43736490995cbd8934bd8c4",
}


def main() -> int:
    ok = True
    for rel, expected in EXPECTED.items():
        encoded = ROOT / f"{rel}.b64"
        target = ROOT / rel
        data = base64.b64decode(encoded.read_text(encoding="ascii"))
        target.write_bytes(data)
        digest = hashlib.sha256(data).hexdigest()
        status = "OK" if digest == expected else "MISMATCH"
        print(f"{status} {rel} {len(data)} bytes sha256={digest}")
        ok = ok and digest == expected
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
