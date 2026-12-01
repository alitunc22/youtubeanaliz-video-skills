"""Senaryodan video üretir. Ayrıntı: python scripts/uret.py --help"""
import sys
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
sys.path.insert(0, str(KLASOR))

import motor  # noqa: E402
import stil  # noqa: E402

if __name__ == '__main__':
    motor.calistir(stil, KLASOR.parent)
