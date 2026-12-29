#!/usr/bin/env python3
"""Run B08 Python reference pipeline (probe -> qualification + phase validation + replay baseline)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEC = os.path.dirname(ROOT)
if EXEC not in sys.path:
    sys.path.insert(0, EXEC)
from _framework import engine as E
if __name__ == "__main__":
    sys.exit(E.run_pipeline_cli("B08", ROOT))
