"""Restore only the tracked text snapshot from immutable upstream paths."""

import hashlib
import json
import urllib.request
from pathlib import Path

root = Path("data/raw")
manifest = json.loads((root / "manifest.json").read_bytes())
for name, spec in manifest["files"].items():
    url = (
        "https://raw.githubusercontent.com/uni-medical/Project-Imaging-X/"
        + manifest["commit"]
        + "/"
        + spec["path"]
    )
    with urllib.request.urlopen(url, timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError("Checksum mismatch for " + name)
    (root / name).write_bytes(data)
