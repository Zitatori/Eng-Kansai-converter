import sys
from dialector.core.loader import load_rules
from dialector.core.engine import apply_rules
from dialector.core.translate import en_to_ja

def main():
    text = sys.stdin.read()
    # 英語→日本語
    ja = en_to_ja(text)
    # 日本語→関西弁
    rules = load_rules("kansai")
    kansai = apply_rules(ja, rules)
    print(kansai)

if __name__ == "__main__":
    main()
