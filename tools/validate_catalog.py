#!/usr/bin/env python3
"""Check public snapshot structure, counts and SHA-256 hashes. No network access."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re
import sys

PREFIXES = {
    "vless": ("vless://",),
    "vmess": ("vmess://",),
    "trojan": ("trojan://",),
    "shadowsocks": ("ss://",),
    "hysteria2": ("hysteria2://", "hy2://"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(root):
    root = Path(root)
    manifest = json.loads((root / "status.json").read_text(encoding="utf-8"))
    require(manifest.get("schema_version") == 1, "unsupported manifest schema")
    state = manifest.get("state")
    files = manifest.get("files")
    total = manifest.get("total_configs")
    require(isinstance(files, list), "files must be a list")
    require(type(total) is int and total >= 0, "invalid total")
    require(state in ("pending", "published"), "invalid state")
    expected = {"README.md", "status.json"}
    if state == "pending":
        require(not files and total == 0 and manifest.get("snapshot_at") is None,
                "pending manifest must not advertise subscription files")
    else:
        stamp = manifest.get("snapshot_at")
        require(isinstance(stamp, str) and stamp.endswith("Z"), "snapshot time must be UTC")
        require(datetime.fromisoformat(stamp.replace("Z", "+00:00")) <= datetime.now(timezone.utc),
                "snapshot time is in the future")
        require(bool(files) and total > 0, "published snapshot must not be empty")
    count = 0
    seen = set()
    for entry in files:
        protocol = entry["protocol"]
        name = entry["path"]
        require(protocol in PREFIXES and name == protocol + ".txt", "invalid file path or protocol")
        require(name not in expected, "duplicate manifest path")
        expected.add(name)
        path = root / name
        require(not path.is_symlink() and path.is_file(), "missing or linked catalog file")
        data = path.read_bytes()
        require(hashlib.sha256(data).hexdigest() == entry["sha256"], "checksum mismatch: " + name)
        require(data.endswith(b"\n") and b"\r" not in data, "expected LF line endings")
        lines = data.decode("utf-8").splitlines()
        require(type(entry["count"]) is int and entry["count"] == len(lines) and bool(lines),
                "entry count mismatch: " + name)
        for line in lines:
            require(line.startswith(PREFIXES[protocol]) and len(line) > len(line.split("://")[0]) + 3,
                    "invalid protocol URI in " + name)
            require(not re.search(r"\s|[\x00-\x1f\x7f]", line), "whitespace or control character in URI")
            require(line not in seen, "duplicate URI")
            seen.add(line)
        count += len(lines)
    require(count == total, "manifest total mismatch")
    combined = manifest.get("combined")
    if combined is not None:
        require(state == "published" and combined.get("path") == "all.txt", "invalid combined file")
        path = root / "all.txt"
        expected.add("all.txt")
        require(path.is_file() and not path.is_symlink(), "missing combined file")
        data = path.read_bytes()
        require(hashlib.sha256(data).hexdigest() == combined["sha256"], "combined checksum mismatch")
        require(data.endswith(b"\n") and b"\r" not in data, "invalid combined line endings")
        lines = data.decode("utf-8").splitlines()
        require(len(lines) == len(set(lines)) == total == combined["count"] and set(lines) == seen,
                "combined file differs from protocol files")
    require(all(p.name in expected and p.is_file() and not p.is_symlink() for p in root.iterdir()),
            "unexpected catalog file or directory")
    return state, count


if __name__ == "__main__":
    try:
        state, count = validate(Path(__file__).resolve().parents[1] / "catalog")
        print(f"Catalog integrity: {state}, {count} entries")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Catalog validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
