# Credits

| What | Where it came from |
| --- | --- |
| Moon heights (`data/t*.json`, `data/s_*.json`) | NASA LRO Lunar Orbiter Laser Altimeter grid `ldem_64.img`, 64 pixels per degree, from the NASA Planetary Data System Geosciences Node. Address and checksum in `SOURCES.md` on the `nasa-originals` branch. |
| Moon photo map (`data/moon.jpg`) | NASA LRO Camera Wide Angle Camera global mosaic, 16 pixels per degree (NASA/GSFC/Arizona State University), from the NASA Planetary Data System. Rebuilt by `tools/terrain/moon.py` from the copy on `nasa-originals`. |
| Earth map (`data/earth.jpg`) | NASA Earth Observatory, Blue Marble: Next Generation, July 2004, by Reto Stöckli |
| Positions of landers, instruments and rovers | NASA and LROC surveyed coordinates (2016 table) and NASA's 2012 reflector catalogue |
| Stars (`data/stars.json`) | Hipparcos catalogue, by way of [d3-celestial](https://github.com/ofrohn/d3-celestial) |
| 3D engine | [three.js](https://github.com/mrdoob/three.js) 0.170.0, MIT, loaded from jsDelivr |
| Fonts | Barlow and Barlow Condensed, loaded from Google Fonts |
| Lander, rover, rocket and cabin models | Made for this project with Blender and code. The command module cabin's switch positions are copied from [NASSP](https://github.com/orbiternassp/NASSP) (GPL-2.0-or-later), and NASSP's cabin mesh was used as a visual and measuring reference: see [NOTICE](NOTICE). |

## Radio clips

Every clip in `data/*.mp3` is cut from NASA's Apollo recordings by `tools/radio/recut.py`, which lists the recording and position of each one. The recordings, with their addresses and checksums, are on the `nasa-originals` branch in `SOURCES.md`:

- Highlight reels for Apollo 11, 12, 14, 15, 16 and 17, from NASA Johnson Space Center's Houston Audio Control Room, marked public domain on the Internet Archive
- Landing recordings for Apollo 11, 12, 16 and 17, from the [Apollo Lunar Surface Journal](https://apollojournals.org/alsj/)

The subtitles are this project's own. The in-app Help links to the journal's full recordings.

## Source check

Every file in `data/` that comes from outside this project now traces to NASA's own servers (checked 2026-12-31):

- Heights: `tools/terrain/prep.py` run on NASA's `ldem_64.img` reproduces every value in the 84 height files exactly.
- Moon map: rebuilt from NASA's mosaic rather than a copy found on GitHub.
- Lunar Surface Journal recordings: the journal's copyright covers its own transcript, commentary and text, not NASA's recordings. It credits the Apollo 11 clip to John Stoll of NASA Johnson; the Apollo 12, 16 and 17 clips carry no credit.

NASA does not endorse this project.
