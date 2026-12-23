#!/usr/bin/env python3
"""Set the auxiliary (side-job) models for every Hermes profile.

Default mapping (edit SMART_MODEL / OTHER_MODEL to change):
  smart auxiliary tasks (compression, review, background review, goal judge,
  curator, kanban decomposer, triage specifier)  -> CommandCode Sonnet 5.6, high
  everything else (titles, approval, vision, mcp, voice, ...) -> CommandCode
  Sonnet 5.6, medium

NOTE: CommandCode gates Opus behind the Provider plan or higher. To switch
the smart slots to Opus once your plan covers it, set SMART_MODEL to
"claude-opus-5-6" and re-run this script.

Usage:  python scripts/set_aux_models.py
"""
import os
import shutil
from pathlib import Path

import yaml

SMART = ["compression", "review", "goal_judge", "background_review", "curator",
         "kanban_decomposer", "triage_specifier"]
OTHER = ["vision", "approval", "mcp", "title_generation", "memory_query_rewrite",
         "tts_audio_tags", "voice_chat", "profile_describer", "group_router",
         "monitor", "moa_reference", "moa_aggregator"]

PROVIDER = "commandcode-anthropic"
SMART_MODEL, OTHER_MODEL = "claude-sonnet-5-6", "claude-sonnet-5-6"


def hermes_home() -> Path:
    local = os.environ.get("LOCALAPPDATA")
    if local and (Path(local) / "hermes").is_dir():
        return Path(local) / "hermes"
    return Path.home() / ".hermes"


def set_task(aux, task, model, effort):
    blk = aux.get(task)
    if not isinstance(blk, dict):
        blk = {}
    blk["provider"] = PROVIDER
    blk["model"] = model
    blk["reasoning_effort"] = effort
    aux[task] = blk


def main():
    home = hermes_home()
    files = [home / "config.yaml"] + sorted(
        p / "config.yaml" for p in (home / "profiles").iterdir() if p.is_dir())
    for f in files:
        if not f.is_file():
            continue
        shutil.copyfile(f, f.with_suffix(".yaml.bak-aux"))
        cfg = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        aux = cfg.get("auxiliary") if isinstance(cfg.get("auxiliary"), dict) else {}
        for t in SMART:
            set_task(aux, t, SMART_MODEL, "high")
        for t in OTHER:
            set_task(aux, t, OTHER_MODEL, "medium")
        cfg["auxiliary"] = aux
        f.write_text(yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True), encoding="utf-8")
        print("updated", f.parent.name if f.parent != home else "default")


if __name__ == "__main__":
    main()
