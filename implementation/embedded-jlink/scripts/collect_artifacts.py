#!/usr/bin/env python3
"""Collect local firmware identity, ELF layout and symbols without target access."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile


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
        with path.open("rb") as source:
            digest = hashlib.file_digest(source, "sha256").hexdigest()
        manifest[role] = {"path": str(path), "sha256": digest}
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
