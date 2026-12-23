#!/usr/bin/env python3
"""Provision (or re-sync) the game studio agent roster from config/roster.json.

Idempotent: creates any missing Hermes profile, copies each persona into
its profile's SOUL.md, sets display name, and applies the model / provider /
reasoning effort to every profile.

Usage (from the repo root):
    python scripts/setup_roster.py              # full provisioning
    python scripts/setup_roster.py --dry-run    # show what would change
    python scripts/setup_roster.py --souls-only # only re-copy SOUL.md files
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def hermes_home() -> Path:
    local = os.environ.get("LOCALAPPDATA")
    if local and (Path(local) / "hermes").is_dir():
        return Path(local) / "hermes"
    return Path.home() / ".hermes"


def profiles_root() -> Path:
    return hermes_home() / "profiles"


def run(cmd, dry, check=True):
    printable = " ".join(str(c) for c in cmd)
    if dry:
        print(f"    would run: {printable}")
        return subprocess.CompletedProcess(cmd, 0)
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def create_profile(agent, dry):
    name = agent["profile"]
    home = profiles_root() / name
    if home.is_dir():
        return False
    print(f"  + creating profile {name}")
    run(["hermes", "profile", "create", name,
         "--description", agent["description"], "--no-alias"], dry)
    return True


def install_soul(agent, dry):
    name = agent["profile"]
    home = profiles_root() / name
    src = ROOT / agent["soul"]
    dst = home / "SOUL.md"
    if not src.is_file():
        print(f"  ! missing soul file {src}")
        return False
    if dst.is_file() and dst.read_text(encoding="utf-8") == src.read_text(encoding="utf-8"):
        return False
    print(f"  ~ SOUL.md -> {name}")
    if not dry:
        shutil.copyfile(src, dst)
    return True


def set_display_name(agent, dry):
    name = agent["profile"]
    py = profiles_root() / name / "profile.yaml"
    if not py.is_file():
        if not dry:
            py.write_text("", encoding="utf-8")
    text = py.read_text(encoding="utf-8-sig") if py.is_file() else ""
    want = f"display_name: {agent['display_name']}"
    if want in text:
        return False
    print(f"  ~ display_name -> {agent['display_name']} ({name})")
    if dry:
        return True
    lines = [ln for ln in text.splitlines() if not ln.startswith("display_name:")]
    lines.insert(0, want)
    py.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return True


def current_setting(name, key):
    r = subprocess.run(["hermes", "-p", name, "config", "get", key],
                       capture_output=True, text=True)
    return r.stdout.strip().splitlines()[-1].strip() if r.stdout.strip() else ""


def apply_settings(agent, settings, dry):
    name = agent["profile"]
    changed = False
    for key, value in (("model.default", settings["model"]),
                       ("model.provider", settings["provider"]),
                       ("agent.reasoning_effort", settings["reasoning_effort"]),
                       ("fallback_providers", json.dumps(settings.get("fallback_providers")) if settings.get("fallback_providers") else None)):
        if not value:
            continue
        if current_setting(name, key) == str(value):
            continue
        changed = True
        if dry:
            print(f"    would set: {key} = {value}")
        else:
            run(["hermes", "-p", name, "config", "set", key, str(value)])
    if changed:
        print(f"  ~ settings -> {name}: {settings['model']} / {settings['provider']} / {settings['reasoning_effort']}")
    return changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--souls-only", action="store_true")
    args = ap.parse_args()

    manifest = json.loads((ROOT / "config" / "roster.json").read_text(encoding="utf-8"))
    settings = manifest.get("settings", {})
    agents = manifest["agents"]

    print(f"Hermes home: {hermes_home()}")
    for agent in agents:
        print(f"- {agent['profile']} ({agent['display_name']})")
        if args.souls_only:
            install_soul(agent, args.dry_run)
            continue
        created = create_profile(agent, args.dry_run)
        if created and not args.dry_run:
            # give the CLI a moment to finish writing the profile home
            import time; time.sleep(0.5)
        install_soul(agent, args.dry_run)
        set_display_name(agent, args.dry_run)
        apply_settings(agent, settings, args.dry_run)

    print("Done." + (" (dry run — nothing changed)" if args.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
