#!/usr/bin/env python3
"""Regroup a multi-take session into script order as lossless numbered pieces.

Usage: resequence.py <spec.json> [--dry-run]

spec.json:
{
  "clips":  ["/abs/IMG_2390.MOV", ...],          # recording order = the order joined for `analyze`
  "chunks": "/abs/workdir/chunks.json",           # from `reel.py analyze` on the joined master
  "skip_start": 35.0,                             # optional: drop the first N seconds of clip 1
  "lines": {"1": [9, 12, 13], "2": [17, 18]},     # script line -> chunk ids (C### numbers)
  "extras": [279, 280],                           # optional: off-script chunks, placed last
  "out": "/Users/Lucas/Movies/reels/<name>/script-order"   # under ~/Movies: Edits is sandboxed
}

Unlisted chunks (junk, breaths, empty) ride with the next listed take in the same clip.
Every second of footage is kept; only the ORDER changes.

Why pieces, not one file: each iPhone recording carries its own HEVC parameter sets.
ffmpeg concat keeps only clip 1's (clips 2-7 decode green); an AVFoundation passthrough join
keeps all of them, but CapCut glitches when they switch mid-file and QuickTime ignores the
rotation. One file needs a re-encode. The pieces go onto the Edits timeline in order instead.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def duration(path):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path))


def keyframes(path):
    # Passthrough cuts can only start on a keyframe (~1s apart on iPhone footage).
    out = run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time,flags",
              "-of", "csv=p=0", path)
    return [float(t) for t, f in (l.split(",")[:2] for l in out.splitlines()) if "K" in f]


def main():
    spec = json.loads(Path(sys.argv[1]).read_text())
    dry = "--dry-run" in sys.argv
    clips = spec["clips"]
    chunks = json.loads(Path(spec["chunks"]).read_text())
    skip = spec.get("skip_start", 0.0)
    durs = [duration(c) for c in clips]
    offs = [sum(durs[:i]) for i in range(len(clips) + 1)]
    kfs = list(ThreadPoolExecutor(len(clips)).map(keyframes, clips))
    clip_of = lambda t: next(i for i in range(len(clips)) if t < offs[i + 1])

    extras_line = 10_000  # sorts after every script line
    owner = {c: int(line) for line, ids in spec["lines"].items() for c in ids}
    owner.update({c: extras_line for c in spec.get("extras", [])})

    label = [owner.get(i) for i in range(len(chunks))]
    for i in range(len(chunks)):
        if label[i] is None:
            ci = clip_of(chunks[i][0])
            label[i] = next((owner[j] for j in range(i + 1, len(chunks))
                             if j in owner and clip_of(chunks[j][0]) == ci), None)
    for i in range(len(chunks)):
        if label[i] is None:
            label[i] = label[i - 1]

    blocks, clipped = [], []
    for ci in range(len(clips)):
        idx = [i for i in range(len(chunks)) if clip_of(chunks[i][0]) == ci and chunks[i][0] >= skip]
        if not idx:
            continue
        kf = kfs[ci]
        start = 0.0 if offs[ci] >= skip else min(k for k in kf if k >= skip - offs[ci])
        cur = label[idx[0]]
        for a, b in zip(idx, idx[1:]):
            if label[b] == cur:
                continue
            a_end, b_start = chunks[a][1] - offs[ci], chunks[b][0] - offs[ci]
            gap = [k for k in kf if a_end + 0.05 <= k <= b_start - 0.05]
            # Latest keyframe in the silence: the pause stays with the take before it.
            cut = gap[-1] if gap else max(k for k in kf if k <= b_start - 0.05)
            if not gap:
                clipped.append((f"C{a:03d}", round(a_end - cut, 2)))
            blocks.append(dict(clip=ci, start=start, end=cut, line=cur))
            start, cur = cut, label[b]
        blocks.append(dict(clip=ci, start=start, end=durs[ci], line=cur))

    if clipped:
        # No keyframe in the silence: the cut would eat the end of a take. Reassign and re-run.
        print("cuts landing inside a take (chunk, secs lost):", clipped)
    order = sorted(enumerate(blocks), key=lambda x: (x[1]["line"], x[0]))
    total = sum(b["end"] - b["start"] for b in blocks)
    print(f"{len(blocks)} pieces, {total / 60:.2f} min")
    if dry:
        return

    out = Path(spec["out"])
    out.mkdir(parents=True, exist_ok=True)

    def cut(job):
        n, b = job
        tag = "extras" if b["line"] == extras_line else f"line{b['line']:02d}"
        # avconvert passthrough keeps Dolby Vision, rotation and the iPhone metadata tracks; ffmpeg -c copy drops DV.
        return subprocess.run(["avconvert", "-s", clips[b["clip"]], "-p", "PresetPassthrough",
                               "-o", str(out / f"{n + 1:03d}_{tag}.mov"), "--start", f"{b['start']:.6f}",
                               "--duration", f"{b['end'] - b['start']:.6f}", "--replace",
                               "--disableMetadataFilter"], capture_output=True).returncode

    failed = sum(map(bool, ThreadPoolExecutor(4).map(cut, enumerate(b for _, b in order))))
    print(f"wrote {len(order) - failed}/{len(order)} to {out}")


if __name__ == "__main__":
    main()
