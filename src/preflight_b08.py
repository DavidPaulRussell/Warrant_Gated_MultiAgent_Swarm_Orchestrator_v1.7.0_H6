#!/usr/bin/env python3
"""Preflight for B08: validates evidence/files/replay/pytest and toolchain availability."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEC = os.path.dirname(ROOT)
if EXEC not in sys.path:
    sys.path.insert(0, EXEC)
from _framework import engine as E
if __name__ == "__main__":
    sys.exit(E.preflight_cli("B08", ROOT))
