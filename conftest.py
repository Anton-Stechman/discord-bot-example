# Root conftest.py — ensures the repo root is on sys.path so that
# `import bot` works from any test file.
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
