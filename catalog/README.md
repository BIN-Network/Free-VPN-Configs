# Public catalog

`status.json` is the authoritative index. No client should import a pending snapshot. A published snapshot contains a positive number of authorized verified entries in UTF-8 text files, listed in the manifest with SHA-256 checksums.

File convention: `<protocol>.txt`; one URI per line, LF line endings, no private or internal records. A snapshot with no approved entries is not a published subscription.

Schema: `schema_version`, `state` (`pending` or `published`), `snapshot_at` (UTC ISO 8601, null while pending), `total_configs`, and `files` (each with `path`, `protocol`, `count`, `sha256`).
