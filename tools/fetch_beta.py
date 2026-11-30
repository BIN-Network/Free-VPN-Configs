#!/usr/bin/env python3
"""Download the approved Android beta and validate its exact size and hash."""
import hashlib
import json
from pathlib import Path
import sys
import urllib.request

root = Path(__file__).resolve().parents[1]
meta = json.loads((root / "releases/beta.json").read_text())
if len(sys.argv) != 2 or sys.argv[1] != meta["tag"]:
    raise SystemExit("Release tag does not match approved metadata")
if meta["url"] != "https://api.master-business.ru/api/bin/download/" + meta["version"] + "/apk":
    raise SystemExit("Unexpected download origin")
out = root / "dist"
out.mkdir(exist_ok=True)
target = out / meta["filename"]
h = hashlib.sha256()
size = 0
with urllib.request.urlopen(meta["url"], timeout=90) as response, target.open("wb") as stream:
    if response.geturl() != meta["url"]:
        raise SystemExit("Unexpected download redirect")
    while chunk := response.read(1024 * 1024):
        size += len(chunk)
        if size > meta["bytes"]:
            raise SystemExit("Unexpected APK size")
        h.update(chunk)
        stream.write(chunk)
if size != meta["bytes"] or h.hexdigest() != meta["sha256"]:
    target.unlink(missing_ok=True)
    raise SystemExit("APK integrity check failed")
(out / "SHA256SUMS").write_text(f"{h.hexdigest()}  {target.name}\n")
print("Verified", target.name, size, h.hexdigest())
