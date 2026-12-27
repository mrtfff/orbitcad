#!/usr/bin/env python3
"""orbit-tool kolay başlatıcı / convenience launcher.

Kullanım:
    python arac/hesapla.py presets
    python arac/hesapla.py run --preset earth --altitude-km 400 --speed-kms 7.6726 ...
    python arac/hesapla.py run --config arac/ornekler/01-dunya-400km-dairesel.json
    python arac/hesapla.py sweep --preset earth --rotation-mode static --altitude-km 400
    python arac/hesapla.py verify
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from orbit_tool.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
