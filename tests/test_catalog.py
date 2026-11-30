import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from tools.validate_catalog import validate


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.manifest = dict(schema_version=1, state="pending", snapshot_at=None,
                             total_configs=0, files=[])

    def check(self):
        (self.root / "status.json").write_text(json.dumps(self.manifest), encoding="utf-8")
        return validate(self.root)

    def published(self, data=b"vless://example.invalid\n"):
        (self.root / "vless.txt").write_bytes(data)
        self.manifest.update(state="published", snapshot_at="2025-01-01T00:00:00Z",
                             total_configs=len(data.splitlines()),
                             files=[dict(path="vless.txt", protocol="vless",
                                         count=len(data.splitlines()),
                                         sha256=hashlib.sha256(data).hexdigest())])

    def test_pending(self):
        self.assertEqual(self.check(), ("pending", 0))

    def test_unlisted_file_rejected(self):
        (self.root / "vless.txt").write_text("unlisted")
        with self.assertRaises(ValueError):
            self.check()

    def test_published(self):
        self.published()
        self.assertEqual(self.check(), ("published", 1))

    def test_combined(self):
        self.published()
        data = (self.root / "vless.txt").read_bytes()
        (self.root / "all.txt").write_bytes(data)
        self.manifest["combined"] = dict(path="all.txt", count=1, sha256=hashlib.sha256(data).hexdigest())
        self.assertEqual(self.check(), ("published", 1))
        (self.root / "all.txt").write_text("wrong")
        with self.assertRaises(ValueError):
            self.check()

    def test_bad_checksum(self):
        self.published()
        (self.root / "vless.txt").write_text("changed")
        with self.assertRaises(ValueError):
            self.check()

    def test_duplicates(self):
        self.published(b"vless://example.invalid\nvless://example.invalid\n")
        with self.assertRaises(ValueError):
            self.check()

    def test_wrong_protocol(self):
        self.published(b"trojan://example.invalid\n")
        with self.assertRaises(ValueError):
            self.check()


if __name__ == "__main__":
    unittest.main()
