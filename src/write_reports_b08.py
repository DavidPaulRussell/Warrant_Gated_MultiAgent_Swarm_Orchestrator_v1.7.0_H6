#!/usr/bin/env python3
"""Regenerate B08 markdown reports, dossier copies, artifacts digest and build receipt."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEC = os.path.dirname(ROOT)
if EXEC not in sys.path:
    sys.path.insert(0, EXEC)
from _framework import engine as E
if __name__ == "__main__":
    E.write_docs_for_root("B08", ROOT)
