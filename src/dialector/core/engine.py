import regex as re

def apply_rules(text: str, rules: list[dict]) -> str:
    out = text
    for rule in rules:
        pattern = rule["pattern"]
        repl = rule["replacement"]
        out = re.sub(pattern, repl, out)
    return out
