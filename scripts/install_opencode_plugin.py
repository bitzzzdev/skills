#!/usr/bin/env python3
"""Install the shared-skills OpenCode plugin into the global plugin directory."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path

PLUGIN_NAME = "agent-skills-sync"
MANAGED_MARKER = ".agent-skills-installer-managed"
REPOSITORY_MARKER = ".agent-skills-repo"


def default_config_dir() -> Path:
    xdg = os.environ.get("XDG_CONFIG_HOME", "")
    if xdg and Path(xdg).is_absolute():
        return Path(xdg) / "opencode"
    return Path.home() / ".config" / "opencode"


def validate_source(source: Path) -> Path:
    source = source.expanduser().resolve(strict=True)
    required = (
        source / "package.json",
        source / "src" / "index.ts",
        source / "src" / "core.ts",
    )
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        raise ValueError("OpenCode plugin source is incomplete: " + ", ".join(missing))
    return source


def validate_destination(destination: Path) -> None:
    if destination.is_symlink():
        raise ValueError(f"Refusing to replace symlink destination: {destination}")
    if destination.exists():
        if not destination.is_dir():
            raise ValueError(f"Plugin destination is not a directory: {destination}")
        marker = destination / MANAGED_MARKER
        if marker.is_symlink() or not marker.is_file():
            raise ValueError(
                f"Refusing to replace an unmanaged OpenCode plugin directory: {destination}"
            )


def install_plugin(source: Path, config_dir: Path, dry_run: bool = False) -> Path:
    source = validate_source(source)
    config_dir = config_dir.expanduser()
    plugins_dir = config_dir / "plugins"
    if plugins_dir.is_symlink():
        raise ValueError(f"Refusing symlink plugin directory: {plugins_dir}")

    destination = plugins_dir / PLUGIN_NAME
    validate_destination(destination)
    repository_path = str(source.parent.resolve())

    if dry_run:
        print(f"Would install OpenCode plugin: {source} -> {destination}")
        print(f"Would configure skills repository: {repository_path}")
        return destination

    plugins_dir.mkdir(parents=True, exist_ok=True)
    if plugins_dir.is_symlink():
        raise ValueError(f"Refusing symlink plugin directory: {plugins_dir}")

    temporary_root = Path(tempfile.mkdtemp(prefix=".agent-skills-sync-", dir=plugins_dir))
    staged = temporary_root / PLUGIN_NAME
    backup = temporary_root / "previous"
    try:
        shutil.copytree(
            source,
            staged,
            ignore=shutil.ignore_patterns(
                ".git", "node_modules", "__pycache__", "*.pyc", ".DS_Store"
            ),
        )
        (staged / MANAGED_MARKER).write_text(
            "Managed by the shared agent-skills installer.\n", encoding="utf-8"
        )
        repository_marker = staged / REPOSITORY_MARKER
        repository_marker.write_text(repository_path + "\n", encoding="utf-8")
        repository_marker.chmod(0o644)

        had_previous = destination.exists()
        if had_previous:
            os.replace(destination, backup)
        try:
            os.replace(staged, destination)
        except Exception:
            if had_previous and backup.exists():
                os.replace(backup, destination)
            raise
        if backup.exists():
            shutil.rmtree(backup)
    finally:
        shutil.rmtree(temporary_root, ignore_errors=True)

    print(f"Installed OpenCode plugin: {destination}")
    print(f"Skills repository: {repository_path}")
    print("OpenCode discovers this package from its global plugins directory.")
    print("Restart OpenCode if the plugin is not loaded in the current session.")
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--config-dir", type=Path, default=default_config_dir())
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        install_plugin(args.source, args.config_dir, args.dry_run)
    except (OSError, ValueError) as error:
        print(f"OpenCode plugin installation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
