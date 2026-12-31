#!/usr/bin/env python3
"""data/earth.jpg from NASA's Blue Marble map on the nasa-originals branch.

    python3 tools/terrain/earth.py ../nasa-originals
"""
import os, sys
from PIL import Image
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
im = Image.open(os.path.join(sys.argv[1], "earth", "world.topo.bathy.200407.3x5400x2700.jpg")).convert("RGB")
im.resize((4096, 2048), Image.LANCZOS).save(os.path.join(root, "data", "earth.jpg"), quality=86, subsampling=0, optimize=True)
