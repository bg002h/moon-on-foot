# Moon on foot

A first-person 3D Moon for iPhone, in a web page. Walk or drive at any site, fly the lunar module down, launch and dock, or fly a whole Apollo-style mission from the pad to splashdown.

## Run it

It is a static site with no build step. Any web server will do:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Opening `index.html` straight from disk will not work, because the page loads its files from `data/`.

three.js 0.170.0 comes from jsDelivr and the fonts from Google Fonts, so it needs a connection.

## Put it online with GitHub Pages

In the repository, go to Settings, then Pages, and deploy from the `main` branch, root folder. On a free GitHub plan the repository has to be public for this.

## What is where

| Path | What it is |
| --- | --- |
| `index.html` | Page structure, the Help text and most of the styles |
| `style.css` | Base styles |
| `app.js` | The whole app: terrain, walking, rover, lander, launch, flight home, radio |
| `data/` | Terrain tiles, maps, 3D models, textures and radio clips (62 MB) |
| `build.py` | Folds the page, styles and script into a single `dist/index.html` |
| `tests/` | Playwright scripts that drive the app in a phone-sized Chrome |
| `tools/` | Scripts that made the files in `data/` |

`app.js` was assembled from smaller files by a chain of patches, so it is dense. It is now the source: edit it directly.

## Tests

The scripts in `tests/` were written one feature at a time. They print results and take screenshots rather than pass or fail. `t200.py` flies a full mission using only the Skip button.

```sh
npm install three@0.170.0
pip install playwright
python3 -m http.server 8123 &
PYTHONPATH=tests python3 tests/t200.py
```

They expect Chrome at `/usr/bin/google-chrome`; change that in `tests/t6.py`. They use `window.moonDebug`, which `build.py` strips out of the single-page version.

## Tools

`tools/radio/recut.py`, `tools/terrain/earth.py` and `tools/terrain/moon.py` rebuild the radio clips, Earth map and Moon map from the `nasa-originals` branch.

The rest are kept for reference and will not run as they are. They have fixed paths under `/home/claude` and need large inputs that are not in this repository, such as NASA's LOLA elevation grid. The model scripts use Blender.

## Known limits

- Tested only in desktop Chrome at iPhone size, never on a real iPhone.
- Real heights are on a 474 m grid. Craters, grain and rocks smaller than that are generated.
- Where instruments sit inside each landing site is approximate.
- Lunar orbit is always over the equator.
- The rover's boosters, top speed and trip home to Earth are made up.

## Credits

See [CREDITS.md](CREDITS.md).

## License

This project is dedicated to the public domain under [CC0 1.0](LICENSE). Use it for anything, with no permission or credit needed.

If you need it under a license instead, pick any one you like, existing now or in the future, and use it under that.

The NASA files in `data/` and on the `nasa-originals` branch were already public domain, and no license here applies to them. NASA does not endorse this project, and nothing here grants any right to NASA's name or logos.

## The live copy

The public app is a Claude artifact. It is updated by hand from `python3 build.py`, so a push here does not change it.
