#!/usr/bin/env python3
"""Cut every radio clip in data/ from NASA's recordings.

The recordings live on the nasa-originals branch (see its SOURCES.md):

    git worktree add ../nasa-originals origin/nasa-originals
    python3 tools/radio/recut.py ../nasa-originals

Needs ffmpeg. Writes the mp3s to data/ and the subtitles and timings into app.js.
A piece is (from, to, offset): clip time t plays the recording at t + offset.
The highlight reels leave out pauses, so launches are put back on the real clock.
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(sys.argv[1], "audio")
DATA = os.path.join(ROOT, "data")
REEL = lambda m: f"Apollo{m}Highlights.mp3"
JOURNAL = {"11": "a11a1023114-4746.mp3", "12": "a12a.1101331.mp3", "16": "a16a1042126.mp3", "17": "a17a_1124856_to_1130348.mp3"}
P, H, MC = "Launch control", "Houston", "Mission control"

# mission: file: clip: (recording, pieces, new subtitles or None to keep the ones in app.js)
R, J = "reel", "journal"
CLIPS = {
"11": {
 "launch": {
  "launch": (R, [(-17.1, 16.5, 125.6), (34.2, 38.6, 110.55)], [
    [-15.1, -13.2, P, "Minus 15 seconds. Guidance is internal."], [-12.3, -8.6, P, "12, 11, 10, 9…"], [-8.4, -6.2, P, "Ignition sequence starts."],
    [-5.9, .5, P, "6, 5, 4, 3, 2, 1, zero."], [.6, 2.3, P, "All engine running."], [2.5, 4.8, P, "Lift-off! We have a lift-off,"],
    [4.9, 8.8, P, "32 minutes past the hour. Lift-off on Apollo 11."], [12.4, 13.8, P, "Tower clear."],
    [34.8, 38, "Armstrong", "Roll’s complete, and the pitch is programmed."]]),
  "orbit": (R, [(0, 22, 171.39)], None),
  "gotli": (R, [(0, 11, 202.6)], None),
  "burn": (R, [(0, 1.9, 221.75), (1.9, 5.08, 227.85)], None),
  "ride": (R, [(0, 3.9, 285.47), (3.9, 9.2, 286.52)], [
    [.2, 4.2, "Armstrong", "Hey Houston, Apollo 11. That Saturn gave us a magnificent ride."], [4.5, 9, H, "Roger, 11. We’ll pass that on, and it certainly looks like you’re well on your way now."]]),
  "goloi": (R, [(0, 5.1, 644.02)], None),
  "corner": (R, [(0, 6.3, 658.02)], None)},
 "home": {
  "home": (R, [(0, 2.45, 2357.0), (2.45, 9.2, 2361.6)], None),
  "contact": (R, [(0, 4.96, 2876.7)], None),
  "cigars": (R, [(0, 6.55, 2979.1)], None),
  "board": (R, [(0, 9.4, 2985.65), (9.4, 19.1, 2987.45), (19.1, 21.1, 2987.8)], None)},
 "radio": {
  "pitchover": (J, [(0, 19.5, 655.1)], None), "at300": (J, [(0, 8.4, 749.84)], None), "at220": (J, [(0, 12.3, 779.24)], None),
  "at100": (J, [(0, 7, 808.46)], None), "at75": (J, [(0, 8.8, 818.12)], None), "at40": (J, [(0, 8, 840.25)], None),
  "at20": (J, [(0, 4.7, 850.82)], None), "contact": (J, [(0, 5, 863.08)], None), "landed": (J, [(0, 15.9, 884.68)], None),
  "step": (R, [(0, 8.4, 1641.84)], None), "lastwords": (R, [(0, 8.56, 2055.14)], None),
  "ascent": (R, [(0, 9.9, 2144.0), (9.9, 18.2, 2150.04)], None)}},
"12": {
 "launch": {
  "launch": (R, [(-10, 8, 32.62), (14, 20.6, 31.2), (32.4, 36, 26.34), (39.9, 43.6, 26.44), (61.4, 80.4, 26.8), (94.9, 107.6, 19.3), (116.2, 119.4, 11.32)], [
    [-9.9, -7.5, P, "10, 9, 8…"], [-7.4, -5.6, P, "Ignition sequence start."], [-5.5, -.3, P, "6, 5, 4, 3, 2, 1…"], [0, 2.3, P, "Zero. All engines running. Commit."],
    [2.4, 7.6, P, "Lift-off! We have lift-off, 11:22 am Eastern Standard Time."], [14.4, 19, "Conrad", "I got a pitch and a roll program, and this baby’s really going!"],
    [19, 20.4, H, "Roger, Pete."], [32.9, 35.2, "Conrad", "Roll’s complete."], [40.4, 43, H, "Mark. One Bravo."], [61.8, 64, "Conrad", "Okay, we just lost the platform, gang."],
    [64, 67.1, "Conrad", "I don’t know what happened here. We had everything in the world drop out."], [67.3, 68, H, "Roger."],
    [71.5, 75.3, "Conrad", "Fuel cell lights, and AC bus light. Fuel cell disconnect."], [75.4, 80, "Conrad", "AC bus overload 1 and 2, main bus A and B out."],
    [95.3, 99, H, "Apollo 12, Houston. Try SCE to auxiliary. Over."], [99.7, 101.6, "Conrad", "NCE to auxiliary?"], [102.4, 107, H, "SCE. SCE to auxiliary."],
    [116.6, 119, H, "Mark. One Charlie."]]),
  "burn": (R, [(0, 13, 295.3)], None)},
 "radio": {
  "pitchover": (J, [(0, 15.7, 1048.86)], None), "at300": (J, [(0, 9.5, 1152.38)], None), "at200": (J, [(0, 8.6, 1178.14)], None),
  "at96": (J, [(0, 8.2, 1202.7)], None), "at50": (J, [(0, 7, 1216.42)], None), "at30": (J, [(0, 6.4, 1235.96)], None),
  "at18": (J, [(0, 4.9, 1242.38)], None), "contact": (J, [(0, 3.3, 1248.7)], None),
  "landed": (J, [(0, 4.9, 1273.3)], [[.1, 2, "Bean", "Outstanding, man!"], [3.7, 4.8, "Bean", "Beautiful!"]]),
  "step": (R, [(0, 6, 1145.3)], None)}},
"14": {
 "launch": {
  "launch": (R, [(-10, 17.5, 41.97), (28.4, 44.7, 31.32)], [
    [-9.9, -7.3, P, "10, 9, 8…"], [-7.2, -5, P, "Ignition sequence start."], [-4.9, -.3, P, "5, 4, 3, 2, 1…"], [0, 2.7, P, "Zero. Launch commit."],
    [2.8, 8.3, P, "Lift-off! We have lift-off with Apollo 14, three minutes past the hour."], [10.8, 12.6, P, "The tower is clear."],
    [13.6, 16.6, H, "You have good thrust on all five."], [28.7, 30.4, "Shepard", "Okay, we have roll complete."], [30.5, 31.9, H, "Roger. Roll complete."],
    [32.1, 38, P, "Shepard reports roll program completed. Pitch profile still in progress."], [38.7, 43, H, "Stand by for mode one Bravo. Mark. One Bravo now."],
    [43.3, 44.7, "Shepard", "Okay. We’re at one Bravo."]]),
  "orbit": (R, [(0, 10.96, 113.75)], None), "burn": (R, [(0, 11.87, 175.41)], None)},
 "radio": {"contact": (R, [(0, 6, 903.08)], None), "landed": (R, [(0, 6.77, 909.3)], None), "step": (R, [(0, 5.85, 950.24)], None)}},
"15": {
 "launch": {
  "launch": (R, [(-10, 8.5, 25.72), (8.5, 31, 25.98), (31, 49.7, 26.3)], None),
  "burn": (R, [(0, 2.8, 140.98), (2.8, 6.2, 150.47)], None)},
 "radio": {"contact": (R, [(0, 3.4, 677.08)], None), "landed": (R, [(0, 6.04, 680.98)], None),
  "step": (R, [(0, 8.4, 998.8)], [[.3, 4.2, "Radio", "Boy, that’s a big mountain when you’re down here looking up, isn’t it?"], [4.2, 8.3, "Radio", "My, oh my. It’s as big a mountain as I ever looked up."]])}},
"16": {
 "launch": {
  "launch": (R, [(-10, 7.6, 73.32), (8.2, 10.5, 69.43), (13.4, 22, 67.72), (22.9, 28.9, 68.08), (63.3, 66.7, 41.0)], [
    [-9.9, -8.1, P, "10, 9…"], [-8, -5.4, P, "We have ignition sequence start."], [-4.5, -.2, P, "The engines now building up to 7.7 million pounds of thrust."],
    [.6, 3.1, P, "We have a launch commit, and we have a lift-off!"], [3.1, 4.8, P, "The swing arms moving back."], [8.8, 10.2, P, "We cleared the tower."],
    [13.9, 15.5, P, "Houston is now controlling."], [15.5, 17.3, H, "You have good thrust in all five."], [17.3, 20.3, P, "Pitch and roll program started."],
    [23.2, 28.5, P, "16 now maneuvering to its proper flight path attitude. Mark, 27 seconds."], [63.6, 66.6, H, "You’re feet wet now, 16."]]),
  "gotli": (R, [(0, 9, 131.44), (9, 13.5, 131.71)], None)},
 "radio": {"contact": (R, [(0, 3.2, 702.54)], None), "landed": (J, [(0, 7.6, 586.16), (7.6, 12.86, 564.96)], None),
  "step": (R, [(0, 10.2, 930.4)], [[.3, 5.2, "Young", "There you are, mysterious and unknown Descartes."], [5.2, 7, "Young", "Highland plains."], [7, 10.1, "Young", "Apollo 16 is gonna change your image."]])}},
"17": {
 "launch": {"launch": (R, [(-10, 9.9, 89.8), (9.9, 22.8, 90.02)], [
    [-10, -6.3, P, "10, 9, 8, 7…"], [-6.2, -2.3, P, "Ignition sequence started. All engines are started."], [-2.2, -.1, P, "We have ignition. 2, 1…"],
    [0, 3.2, P, "Zero. We have a lift-off! We have a lift-off,"], [3.2, 9.8, P, "and it’s lighting up the area. It’s just like daylight here at Kennedy Space Center as the Saturn V is moving off the pad."],
    [10.1, 12.2, P, "It has now cleared the tower."], [13.5, 14.8, "Cernan", "We’re in a roll, Bob."], [14.8, 18.1, H, "Roger, Geno. Looking great. Thrust good on all five engines."],
    [18.4, 20, "Cernan", "Okay, babe. It’s looking good here."], [20, 22, "Cernan", "Roll is complete. We are pitching."]])},
 "home": {"post": (R, [(0, 24.87, 1852.35)], None)},
 # these play on their own, one file each; their subtitles sit with the other Apollo 17 clips in app.js
 "single": {"lastwords": (R, [(0, 17.8, 1546.12)], None), "ascent": (R, [(0, 11.2, 1586.2)], None), "step": (R, [(0, 11.9, 731.0)], None),
  "pitchover": (J, [(0, 7.7, 618.0)], None), "p66": (J, [(0, 2.2, 709.3)], None), "at200": (J, [(0, 5.8, 713.0)], None), "forward": (J, [(0, 6, 733.0)], None),
  "touchdown": (J, [(0, 11.5, 759.9)], None), "tenfeet": (J, [(0, 1.4, 774.3)], None), "contact": (J, [(0, 1.5, 776.0)], None), "landed": (J, [(0, 6.3, 789.4)], None)}},
}

tmp = tempfile.mkdtemp()
ff = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *map(str, a)], check=True)

def decoded(name, cache={}):
    """The recording as a wav. Seeking inside these mp3s directly can land seconds off."""
    if name not in cache:
        cache[name] = os.path.join(tmp, name + ".wav")
        ff("-i", os.path.join(SRC, name), "-ac", 1, cache[name])
    return cache[name]

def make(mission, clip, where, pieces, group):
    """One clip as a wav: its pieces at their own times, with silence between."""
    src = decoded(REEL(mission) if where == R else JOURNAL[mission])
    lo, hi = pieces[0][0], pieces[-1][1]
    band = "highpass=f=180,lowpass=f=5200" if group in ("radio", "single") else "highpass=f=120"
    inputs, graph = [], []
    for i, (a, b, off) in enumerate(pieces):
        inputs += ["-ss", f"{a + off:.3f}", "-t", f"{b - a:.3f}", "-i", src]
        joins = lambda x, y: abs(x - y) < .01
        fin = .02 if i and joins(pieces[i - 1][1], a) else .04
        fout = .02 if i + 1 < len(pieces) and joins(pieces[i + 1][0], b) else .1
        graph.append(f"[{i}]aformat=channel_layouts=mono,aresample=44100,{band},afade=t=in:d={fin},afade=t=out:st={b - a - fout:.3f}:d={fout},adelay={round((a - lo) * 1000)}[p{i}]")
    n = len(pieces)
    graph.append("".join(f"[p{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,loudnorm=I=-17:TP=-2:LRA=9,aresample=44100,asetpts=N/SR/TB,apad,atrim=0:{hi - lo:.3f}[o]")
    out = os.path.join(tmp, f"{mission}_{group}_{clip}.wav")
    ff(*inputs, "-filter_complex", ";".join(graph), "-map", "[o]", "-ac", 1, out)
    got = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
    assert abs(got - (hi - lo)) < .05, (mission, clip, got, hi - lo)
    return out, hi - lo

app = open(os.path.join(ROOT, "app.js"), encoding="utf-8").read()
def table(start):
    i = app.index(start) + 3
    d, n = json.JSONDecoder().raw_decode(app[i:])
    return i, n, d
A, B = '...{"Apollo 11 ^"', '...{"Apollo 11":{"dir":"data/a11_","c":{"pitchover"'
flights, landings = table(A)[2], table(B)[2]
ff("-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", .4, os.path.join(tmp, "gap.wav"))
mp3 = ["-c:a", "libmp3lame", "-b:a", "64k", "-ac", 1, "-map_metadata", -1]

for m, groups in CLIPS.items():
    for group, clips in groups.items():
        if group == "single":
            for c, (where, pieces, _) in clips.items():
                ff("-i", make(m, c, where, pieces, group)[0], *mp3, os.path.join(DATA, f"a{m}_{c}.mp3"))
            continue
        book = landings[f"Apollo {m}"] if group == "radio" else flights[f"Apollo {m} ^"]
        at, parts = 0, []
        for c, (where, pieces, lines) in clips.items():
            wav, length = make(m, c, where, pieces, group)
            old = book["c"][c]
            if lines:
                lead = -pieces[0][0]
                lines = [[round(a + lead, 2), round(b + lead, 2), who, words] for a, b, who, words in lines]
            stamp = "" if group == "radio" and c == "step" and lines else old[3]
            book["c"][c] = [group, round(at, 2), round(length, 2), stamp, lines or old[4]]
            parts += [wav, os.path.join(tmp, "gap.wav")]
            at += length + .4
        lst = os.path.join(tmp, "list.txt")
        open(lst, "w").write("".join(f"file '{p}'\n" for p in parts[:-1]))
        ff("-f", "concat", "-safe", 0, "-i", lst, *mp3, os.path.join(DATA, f"a{m}_{group}.mp3"))
        print(f"a{m}_{group}.mp3", round(at, 1), "s")

for start, book in ((B, landings), (A, flights)):
    i, n, _ = table(start)
    app = app[:i] + json.dumps(book, ensure_ascii=False, separators=(",", ":")) + app[i + n:]
open(os.path.join(ROOT, "app.js"), "w", encoding="utf-8").write(app)
