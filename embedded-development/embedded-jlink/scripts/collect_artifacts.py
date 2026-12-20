#!/usr/bin/env python3
"""Collect local firmware identity, ELF layout and symbols without target access."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--elf", required=True, type=Path)
    parser.add_argument("--image", type=Path)
    parser.add_argument("--tool-prefix", required=True,
                        help="Target GNU-style readelf/nm prefix; use '' for unprefixed tools")
    args = parser.parse_args()
    files = {"elf": args.elf.resolve()}
    if args.image is not None:
        files["image"] = args.image.resolve()
    manifest = {}
    for role, path in files.items():
        manifest[role] = {"path": str(path), "sha256": sha256_file(path)}
    output = Path(tempfile.mkdtemp(prefix="jlink-artifacts-"))
    print(output, flush=True)
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    commands = {
        "layout.txt": [args.tool_prefix + "readelf", "-h", "-l", "-S", str(files["elf"])],
        "symbols.txt": [args.tool_prefix + "nm", "-n", "-S", "--defined-only", str(files["elf"])],
    }
    for name, command in commands.items():
        with (output / name).open("w", encoding="utf-8") as log:
            log.write(json.dumps(command) + "\n")
            log.flush()
            result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT)
        if result.returncode:
            raise SystemExit(f"{command[0]} failed ({result.returncode}); see {output / name}")


if __name__ == "__main__":
    main()
