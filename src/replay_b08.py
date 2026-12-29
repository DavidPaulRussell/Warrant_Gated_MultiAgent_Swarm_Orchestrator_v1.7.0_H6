#!/usr/bin/env python3
"""Cold replay for B08: re-executes probe and recomputes timing-stripped digest."""
import argparse, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEC = os.path.dirname(ROOT)
if EXEC not in sys.path:
    sys.path.insert(0, EXEC)
from _framework import engine as E
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "validation", "replay_check.json"))
    args = ap.parse_args()
    sys.exit(E.replay_pipeline_cli("B08", ROOT, args.out))
