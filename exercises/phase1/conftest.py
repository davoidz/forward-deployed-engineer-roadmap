"""Make every kata directory importable, so tests can `from amounts import ...`."""

import sys
from pathlib import Path

HERE = Path(__file__).parent
for kata in sorted(HERE.glob("k[0-9][0-9]_*")):
    if str(kata) not in sys.path:
        sys.path.insert(0, str(kata))
