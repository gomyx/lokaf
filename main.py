"""lokaf - fragment drop for URLs, in Python"""
import sys

def run(args: list[str]) -> int:
    print("lokaf: fragment-drop ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
