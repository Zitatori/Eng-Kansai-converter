from __future__ import annotations
from pathlib import Path
import os
import yaml
import re

def _candidate_rules_dirs() -> list[Path]:
    here = Path(__file__).resolve()
    cand = []
    env = os.getenv("DIALECTOR_RULES_DIR")
    if env:
        cand.append(Path(env))
    p = here
    for _ in range(6):
        p = p.parent
        cand.append(p / "rules")
    cand.append(here.parents[2] / "rules")
    # ユニーク化
    seen, uniq = set(), []
    for c in cand:
        if c not in seen:
            seen.add(c); uniq.append(c)
    return uniq

def _resolve_rules_file(dialect: str) -> Path:
    for d in _candidate_rules_dirs():
        fp = d / f"{dialect}.yml"
        if fp.exists():
            return fp
    raise FileNotFoundError(f"rules file for '{dialect}' not found")

def _strip_code_fences(text: str) -> str:
    # ```...``` ブロックは全部削除
    return re.sub(r"```[\\s\\S]*?```", "", text)

def load_rules(dialect: str) -> list[dict]:
    fp = _resolve_rules_file(dialect)
    raw = fp.read_text(encoding="utf-8")
    try:
        data = yaml.safe_load(raw) or {}
    except yaml.YAMLError:
        # コードフェンスや余計な行が混ざった場合の自動修復
        cleaned = _strip_code_fences(raw)
        data = yaml.safe_load(cleaned) or {}
    rules = data.get("rules", [])
    rules.sort(key=lambda r: r.get("priority", 0), reverse=True)
    return rules
