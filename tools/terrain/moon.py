#!/usr/bin/env python3
"""data/moon.jpg from NASA's LROC WAC global mosaic on the nasa-originals branch.

    python3 tools/terrain/moon.py ../nasa-originals

The mosaic is 32-bit reflectance, 5760 x 2880, longitude -180..180. The fixed
linear stretch matches the earlier copy of this map to within ~5/255 on average.
"""
import os, sys
import numpy as np
from PIL import Image
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
a = np.fromfile(os.path.join(sys.argv[1], "moon", "WAC_GLOBAL_E000N0000_016P.IMG"), "<f4", offset=23040).reshape(2880, 5760)
s = np.asarray(Image.fromarray(a).resize((4096, 2048), Image.LANCZOS), np.float64)
im = Image.fromarray(np.clip(np.round(1462.96588987 * s - 1.81887084), 0, 255).astype(np.uint8))
im.save(os.path.join(root, "data", "moon.jpg"), quality=80, optimize=True)
