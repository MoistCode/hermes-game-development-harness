#!/usr/bin/env python3
"""One-step setup: paste your OpenCode Go API key and it lands in every
agent profile's .env (plus the main Hermes .env).

Run it from anywhere:
    python scripts/add_opencode_key.py
or double-click add-opencode-key.cmd next to the repo root.

Re-running is safe: it replaces an existing OPENCODE_GO_API_KEY line
instead of adding a duplicate.
"""
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

KEY_NAME = "OPENCODE_GO_API_KEY"
CHECK_URL = "https://opencode.ai/zen/go/v1/models"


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


def check_key(key: str):
    """Best-effort verification against the OpenCode Go models endpoint."""
    req = urllib.request.Request(CHECK_URL, headers={
        "Authorization": f"Bearer {key}",
        "Accept": "application/json",
        # a browser-y UA: the default Python UA gets blocked (403) by the CDN
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    })
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return True, f"HTTP {resp.status}"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code} {e.reason}"
    except Exception as e:  # network issues shouldn't block setup
        return None, str(e)


def _clean(raw: str) -> str:
    # strip control chars (pasted CR/LF/tabs), whitespace, and wrapping quotes
    return "".join(ch for ch in raw if ch >= " ").strip().strip('"').strip("'")


def read_key() -> str:
    print("Hermes game studio — OpenCode Go key setup")
    print("Paste your OpenCode Go API key below, then press Enter. It is shown")
    print("as you paste so you can see it landed; nothing is sent to chat.")
    while True:
        try:
            raw = input("OpenCode Go API key: ")
        except (EOFError, KeyboardInterrupt):
            return ""
        key = _clean(raw)
        if not key:
            print("Nothing pasted — try again (Ctrl+C to cancel).")
            continue
        if len(key) < 10:
            print(f"That looks too short ({len(key)} chars) — the paste may not have landed. Try again.")
            continue
        return key


def main() -> int:
    key = read_key()
    if not key:
        print("Cancelled — nothing changed.")
        return 1

    files = env_files()
    if not files:
        print(f"Could not find any Hermes profile .env files under {hermes_home()}")
        return 1

    print(f"Writing {KEY_NAME} into {len(files)} .env file(s)…")
    for f in files:
        upsert_env(f, KEY_NAME, key)
        print(f"  ~ {f.parent.name or 'main'}")

    ok, detail = check_key(key)
    if ok:
        print(f"Key check: OK ({detail}).")
    elif ok is False:
        print(f"Key check: FAILED ({detail}) — double-check the key, but it was saved.")
    else:
        print(f"Key check: skipped ({detail}).")

    print("Done. Restart any open agent chats so they pick up the new key.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
