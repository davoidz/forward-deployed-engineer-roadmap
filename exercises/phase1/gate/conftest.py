"""Put this folder first on the import path, so your gate modules are found
before any kata module with the same name (store.py, extract.py, ...)."""

import sys
from pathlib import Path

HERE = str(Path(__file__).parent)
if HERE in sys.path:
    sys.path.remove(HERE)
sys.path.insert(0, HERE)
