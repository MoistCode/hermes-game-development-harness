#!/usr/bin/env python3
"""One-step setup: paste your provider API keys and they land in every
agent profile's .env (plus the main Hermes .env).

Handles the two subscription tiers:
  1. OpenCode Go  -> OPENCODE_GO_API_KEY   (primary)
  2. CommandCode  -> COMMANDCODE_API_KEY   (second fallback; OpenRouter is third)
Press Enter at a prompt to skip that key.

Run it from anywhere:
    python scripts/add_provider_keys.py
or double-click add-opencode-key.cmd at the repo root.

Re-running is safe: it replaces an existing line instead of duplicating.
"""
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

PROVIDERS = [
    ("OpenCode Go", "OPENCODE_GO_API_KEY", "https://opencode.ai/zen/go/v1/models"),
    ("CommandCode", "COMMANDCODE_API_KEY", "https://api.commandcode.ai/provider/v1/models"),
]

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"


def hermes_home() -> Path:
    local = os.environ.get("LOCALAPPDATA")
    if local and (Path(local) / "hermes").is_dir():
        return Path(local) / "hermes"
    return Path.home() / ".hermes"


def env_files():
    home = hermes_home()
    files = []
    main = home / ".env"
    if main.is_file():
        files.append(main)
    profiles = home / "profiles"
    if profiles.is_dir():
        for d in sorted(profiles.iterdir()):
            if d.is_dir():
                files.append(d / ".env")
    return files


def upsert_env(path: Path, key: str, value: str) -> None:
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    out, replaced = [], False
    for line in lines:
        if line.startswith(f"{key}="):
            out.append(f"{key}={value}")
            replaced = True
        else:
            out.append(line)
    if not replaced:
        out.append(f"{key}={value}")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def check_key(url: str, key: str):
    """Best-effort verification: 200 => accepted by the provider's endpoint."""
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {key}", "Accept": "application/json", "User-Agent": UA,
    })
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return True, f"HTTP {resp.status}"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code} {e.reason}"
    except Exception as e:
        return None, str(e)


def _clean(raw: str) -> str:
    return "".join(ch for ch in raw if ch >= " ").strip().strip('"').strip("'")


def read_key(label: str) -> str:
    print(f"\n{label} — paste the key below, then press Enter (Enter on its own = skip).")
    while True:
        try:
            raw = input(f"{label} API key: ")
        except (EOFError, KeyboardInterrupt):
            print("\nCancelled.")
            return ""
        key = _clean(raw)
        if not key:
            return ""
        if len(key) < 10:
            print(f"That looks too short ({len(key)} chars) — the paste may not have landed. Try again.")
            continue
        return key


def main() -> int:
    files = env_files()
    if not files:
        print(f"No Hermes .env files found under {hermes_home()} — is Hermes installed?")
        return 1

    print("Hermes game studio — subscription provider keys")
    print("Keys are written to the main .env and all agent profile .env files.")
    changed_any = False
    for label, env_name, url in PROVIDERS:
        key = read_key(label)
        if not key:
            print(f"  {label}: skipped")
            continue
        for f in files:
            upsert_env(f, env_name, key)
        changed_any = True
        ok, detail = check_key(url, key)
        if ok:
            print(f"  {label}: saved to {len(files)} files · check OK ({detail})")
        elif ok is False:
            print(f"  {label}: saved to {len(files)} files · check FAILED ({detail}) — double-check the key")
        else:
            print(f"  {label}: saved to {len(files)} files · check skipped ({detail})")

    if not changed_any:
        print("\nNothing entered — nothing changed.")
        return 1
    print("\nDone. Restart any open agent chats so they pick up the new keys.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
