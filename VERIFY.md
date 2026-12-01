# Verification log — Tiny Robot Coffee Buddy Art Jam

Date: 2026-12-01 (Bangkok). `main.py` run 3 times into 3 different
output directories; all outputs byte-identical to the shipped `robot.png`.

## Source artwork

- File: `robot.png` (draft D, resized 1600→1024, palette-optimised)
- SHA-256: `7594185c5635ad66e4737531267df494355a6eb3940a2376795c8d9619fd9933`
- Size: 273,222 bytes (≤ 1,048,576 ✓)
- Dimensions: 1024 × 1024 px (≤ 1024×1024 ✓)
- Format: valid PNG (signature + IHDR checked by code)

## Runs

| # | Env var set | Output dir | Result |
|---|-------------|------------|--------|
| 1 | `MAKEFUN_OUTPUT_DIR=/tmp/v1` | `/tmp/v1/entry.png` | wrote 273,222 bytes, sha256 matches `robot.png` ✓ |
| 2 | `MAKEFUN_OUTPUT_DIR=/tmp/v2` | `/tmp/v2/entry.png` | wrote 273,222 bytes, sha256 matches `robot.png` ✓ |
| 3 | `OUT_DIR=/tmp/v3` (fallback) | `/tmp/v3/entry.png` | wrote 273,222 bytes, sha256 matches `robot.png` ✓ |

All three outputs: sha256
`7594185c5635ad66e4737531267df494355a6eb3940a2376795c8d9619fd9933`,
1024×1024, valid PNG, 273,222 bytes.

## Checks

- `main.py` is stdlib-only (`os`, `shutil`, `sys`); no network, no
  secrets, does not delete the output dir, does not write `/bot`.
- Gate: PNG ≤ 1 MiB and ≤ 1024×1024 — passed.
