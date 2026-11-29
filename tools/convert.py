#!/usr/bin/env python3
"""
PVE Agent Scripts catalogue builder

Reads every ct/*.sh script and writes catalog.json, the list of apps the
pve-agent command and Eight.ly's converter read. It writes nothing else:
misc/agent-build.func, pve-agent and README.md are edited directly.

Author: Imogen Labs
License: MIT
"""

import json
import os
import re
import sys
import stat
from pathlib import Path
from typing import Optional

# Resolve project root (parent of tools/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CT_DIR = PROJECT_ROOT / "ct"
MISC_DIR = PROJECT_ROOT / "misc"
INSTALL_DIR = PROJECT_ROOT / "install"


def parse_ct_script(filepath: Path) -> Optional[dict]:
    """Parse a ct/*.sh script and extract app metadata."""
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        print(f"  WARN: could not read {filepath}: {e}", file=sys.stderr)
        return None

    lines = content.splitlines()

    entry = {
        "file": filepath.name,
        "app": None,
        "tags": [],
        "cpu": 1,
        "ram": 512,
        "disk": 2,
        "os": "debian",
        "version": "12",
        "unprivileged": True,
        "gpu": False,
        "source_url": None,
        "author": None,
        "has_update_script": False,
        "install_script": None,
    }

    for line in lines:
        stripped = line.strip()

        # Source URL from comment header
        m = re.match(r'^#\s*Source:\s*(https?://\S+)', stripped)
        if m:
            entry["source_url"] = m.group(1).rstrip("|").strip()

        # Author
        m = re.match(r'^#\s*Author:\s*(.+)', stripped)
        if m:
            entry["author"] = m.group(1).strip()

        # APP="Name"
        m = re.match(r'^APP="([^"]*)"', stripped)
        if m:
            entry["app"] = m.group(1)

        # var_tags
        m = re.match(r'^var_tags="\$\{var_tags:-([^}]*)}"', stripped)
        if m:
            entry["tags"] = [t.strip() for t in m.group(1).split(";") if t.strip()]

        # var_cpu
        m = re.match(r'^var_cpu="\$\{var_cpu:-(\d+)}"', stripped)
        if m:
            entry["cpu"] = int(m.group(1))

        # var_ram
        m = re.match(r'^var_ram="\$\{var_ram:-(\d+)}"', stripped)
        if m:
            entry["ram"] = int(m.group(1))

        # var_disk
        m = re.match(r'^var_disk="\$\{var_disk:-(\d+)}"', stripped)
        if m:
            entry["disk"] = int(m.group(1))

        # var_os
        m = re.match(r'^var_os="\$\{var_os:-([^}]*)}"', stripped)
        if m:
            entry["os"] = m.group(1)

        # var_version
        m = re.match(r'^var_version="\$\{var_version:-([^}]*)}"', stripped)
        if m:
            entry["version"] = m.group(1)

        # var_unprivileged
        m = re.match(r'^var_unprivileged="\$\{var_unprivileged:-(\d+)}"', stripped)
        if m:
            entry["unprivileged"] = m.group(1) == "1"

        # var_gpu
        m = re.match(r'^var_gpu="\$\{var_gpu:-([^}]*)}"', stripped)
        if m:
            entry["gpu"] = m.group(1).lower() == "yes"

        # update_script detection
        if re.match(r'^function\s+update_script\s*\(\)', stripped) or re.match(r'^update_script\s*\(\)', stripped):
            entry["has_update_script"] = True

    if not entry["app"]:
        return None

    # Derive install script path
    nsapp = entry["app"].lower().replace(" ", "").replace("-", "")
    # The actual convention uses the filename stem
    stem = filepath.stem  # e.g. "adguard" from "adguard.sh"
    install_path = INSTALL_DIR / f"{stem}-install.sh"
    if install_path.exists():
        entry["install_script"] = f"install/{stem}-install.sh"
    else:
        # Try nsapp variant
        install_path2 = INSTALL_DIR / f"{nsapp}-install.sh"
        if install_path2.exists():
            entry["install_script"] = f"install/{nsapp}-install.sh"

    return entry


def build_catalog():
    """Parse all ct/*.sh scripts and return the catalog."""
    catalog = []
    ct_files = sorted(CT_DIR.glob("*.sh"))

    print(f"Parsing {len(ct_files)} CT scripts...", file=sys.stderr)

    for ct_file in ct_files:
        entry = parse_ct_script(ct_file)
        if entry:
            catalog.append(entry)
        else:
            print(f"  SKIP: {ct_file.name} (no APP= found)", file=sys.stderr)

    print(f"Parsed {len(catalog)} apps successfully.", file=sys.stderr)

    # Deduplicate: when multiple scripts define the same APP name,
    # prefer the one whose filename stem matches the APP name.
    # e.g. scanopy.sh beats netvisor.sh for APP="Scanopy"
    seen: dict[str, int] = {}
    duplicates: list[str] = []
    for i, entry in enumerate(catalog):
        app_name = entry["app"]
        if app_name in seen:
            duplicates.append(app_name)
        seen.setdefault(app_name, i)

    if duplicates:
        for dup_name in set(duplicates):
            entries = [(i, e) for i, e in enumerate(catalog) if e["app"] == dup_name]
            # Prefer the entry whose filename stem matches the app name (case-insensitive)
            app_lower = dup_name.lower().replace(" ", "").replace("-", "")
            best = None
            for i, e in entries:
                stem = e["file"].replace(".sh", "").lower().replace("-", "")
                if stem == app_lower:
                    best = i
                    break
            # If no filename match, keep the last entry (newest)
            if best is None:
                best = entries[-1][0]
            # Mark losers for removal
            for i, e in entries:
                if i != best:
                    print(f"  DEDUP: dropping {e['file']} (duplicate APP=\"{dup_name}\", keeping {catalog[best]['file']})", file=sys.stderr)
                    catalog[i] = None  # type: ignore[assignment]

        catalog = [e for e in catalog if e is not None]
        print(f"After dedup: {len(catalog)} apps.", file=sys.stderr)

    return catalog


def write_catalog(catalog: list[dict]):
    """Write catalog.json to project root."""
    out = PROJECT_ROOT / "catalog.json"
    with open(out, "w") as f:
        json.dump({
            "version": "1.0.0",
            "generated_by": "tools/convert.py",
            "app_count": len(catalog),
            "apps": catalog,
        }, f, indent=2)
    print(f"Wrote {out} ({len(catalog)} apps)", file=sys.stderr)


def main():
    print("=== PVE Agent Scripts Converter ===\n", file=sys.stderr)
    catalog = build_catalog()
    write_catalog(catalog)
    print(f"\nDone. Generated catalog.json ({len(catalog)} apps).", file=sys.stderr)
    print("misc/agent-build.func, pve-agent and README.md are edited directly; this tool never rewrites them.", file=sys.stderr)


if __name__ == "__main__":
    main()
