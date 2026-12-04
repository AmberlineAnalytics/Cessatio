#!/usr/bin/env python3
"""Compatibility wrapper for the installed cessatio compare command."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cessatio.cli import main
from cessatio.scorer.compare import render


if __name__ == "__main__":
    raise SystemExit(main(["compare", *sys.argv[1:]]))
