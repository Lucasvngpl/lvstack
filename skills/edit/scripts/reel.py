#!/usr/bin/env python3
"""Analysis and audio helpers for /edit. The edit itself is applied in Edits through the metapilot-native MCP tools.

Subcommands
  analyze <source> <workdir> [--noise -35]
                                    -> split on silence, transcribe, print numbered speech chunks
  words <plan.json> <transcript>    -> map source-time words onto the cut timeline
  loudnorm <in.mp4> [--lufs -14]    -> write <in>-final.mp4 at -14 LUFS (or --lufs), video stream copied

Plan (overlay/sfx/zoom times are on the CUT timeline, in seconds; x/y/scale use Edits conventions:
x/y = element centre, 0-1 from the top-left; scale = fraction of canvas width):
{
  "source": "/Users/Lucas/Movies/reels/<stem>/raw.MOV",
  "keep": [[12.40, 17.15], [31.02, 35.80]],                 # source ranges, in play order
  "zoom": {"2": 1.08, "8": [[0.0, 1.0], [2.9, 1.0], [2.92, 1.04]]},   # by kept-segment index;
                                                            # number = static, list = [t_in_segment, scale]
  "overlays": [{"file": "/abs/x.png", "start": 1.9, "end": 2.4, "scale": 0.46,
                "x": 0.5, "y": 0.7, "src_start": 0.0}],    # .mov/.mp4 = video B-roll (muted)
  "sfx": [{"file": "/Users/Lucas/Movies/reels/<stem>/Shutter.wav", "start": 1.9, "volume_db": -20}]
}
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# Pinned: 0.8.106 was published broken (npm 404, Oct 2026). Bump after checking a newer one works.
HYPERFRAMES = "hyperframes@0.8.96"


def die(msg):
    sys.exit(f"ERROR: {msg}")


def duration(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(path)], capture_output=True, text=True, check=True).stdout)


# ---------------------------------------------------------------- analyze
def speech_chunks(wav, noise_db=-35, min_silence=0.4, pad=0.08):
    """Speech = everything ffmpeg doesn't call silence. Padding keeps word onsets/tails unclipped."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af",
                        f"silencedetect=noise={noise_db}dB:d={min_silence}", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    total = duration(wav)
    ends += [total] * (len(starts) - len(ends))  # file ending in silence has no silence_end
    chunks, t = [], 0.0
    for s, e in zip(starts, ends):
        if s > t:
            chunks.append([max(t - pad, 0), min(s + pad, total)])
        t = e
    if t < total:
        chunks.append([max(t - pad, 0), total])
    merged = []
    for c in chunks:
        if merged and c[0] <= merged[-1][1]:
            merged[-1][1] = c[1]
        else:
            merged.append(c)
    return [[round(s, 3), round(e, 3)] for s, e in merged if e - s >= 0.25]  # drop clicks/breaths


def analyze(source, workdir, noise_db=-35):
    """Whisper smears word timings across long silences, so: find speech with silencedetect,
    transcribe each speech chunk on its own (accurate timings), then map words back to source time."""
    workdir = Path(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    wav = workdir / "source.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", source, "-ac", "1", "-ar", "16000", str(wav)], check=True)
    chunks = speech_chunks(wav, noise_db)
    if not chunks:
        die(f"no speech found at {noise_db} dB - retry with a lower threshold, e.g. --noise -45")
    # One Whisper run per chunk: transcribing the chunks glued together lets timings drift across
    # joins, so a retake's first words land in the previous take. Per-chunk runs can't cross a join.
    def transcribe(i):
        s, e = chunks[i]
        d = workdir / "chunks" / f"{i:03d}"
        d.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(s), "-to", str(e), "-i", str(wav),
                        str(d / "a.wav")], check=True)
        subprocess.run(["npx", "-y", HYPERFRAMES, "transcribe", str(d / "a.wav"), "-d", str(d), "--model", "small.en"],
                       check=True, capture_output=True)
        return [{"text": w["text"], "start": round(s + w["start"], 3), "end": round(min(s + w["end"], e), 3)}
                for w in load_words(d / "transcript.json")]

    with ThreadPoolExecutor(max_workers=4) as pool:  # 4 parallel Whisper runs; more just fights for CPU
        words = [w for ws in pool.map(transcribe, range(len(chunks))) for w in ws]
    (workdir / "transcript.json").write_text(json.dumps(words))  # source-time words
    (workdir / "chunks.json").write_text(json.dumps(chunks))
    for n, (s, e) in enumerate(chunks):
        text = " ".join(w["text"].strip() for w in words if s <= w["start"] < e)
        gap = s - chunks[n - 1][1] if n else s
        print(f"C{n:03d} [{s:7.2f}-{e:7.2f}] {e - s:5.1f}s  (after {gap:4.1f}s silence) | {text}")


def load_words(path):
    w = json.loads(Path(path).read_text())
    return w if isinstance(w, list) else w["words"]


def print_lines(words, gap=0.6):
    """One line per phrase: a new line starts at a pause >= gap or after . ? !
    Retakes show up as near-duplicate lines; the pause column shows dead space."""
    lines, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if nxt is None or nxt["start"] - w["end"] >= gap or re.search(r"[.?!]$", w["text"].strip()):
            lines.append(cur)
            cur = []
    prev_end = 0.0
    for n, ln in enumerate(lines):
        pause = ln[0]["start"] - prev_end
        text = " ".join(x["text"].strip() for x in ln)
        print(f"L{n:03d} [{ln[0]['start']:7.2f}-{ln[-1]['end']:7.2f}] pause {pause:5.1f}s | {text}")
        prev_end = ln[-1]["end"]


# ---------------------------------------------------------------- words
def cut_offsets(keep):
    out, t = [], 0.0
    for s, e in keep:
        out.append((s, e, t))
        t += e - s
    return out, t


def words_on_cut(plan, transcript):
    """Source-time words -> cut-timeline words, so overlays/zooms can be timed to the edit.
    Words outside every kept range are dropped."""
    offs, _ = cut_offsets(plan["keep"])
    out = []
    for w in load_words(transcript):
        for s, e, off in offs:
            if s <= w["start"] < e:
                out.append({"text": w["text"], "start": round(off + w["start"] - s, 3),
                            "end": round(off + min(w["end"], e) - s, 3)})
                break
    out.sort(key=lambda w: w["start"])
    return out


# ---------------------------------------------------------------- loudnorm
def loudnorm(src, lufs=-14.0):
    """Two-pass loudnorm to `lufs` (default -14) / -1 dBTP; video is stream-copied (no quality loss)."""
    src = Path(src)
    out = src.with_name(src.stem + "-final" + src.suffix)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(src), "-af", f"loudnorm=I={lufs}:TP=-1:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    af = (f"loudnorm=I={lufs}:TP=-1:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    # aac_at (AudioToolbox), not ffmpeg's aac: on year-2026-v2 the built-in encoder at 256k turned a -1.8 dBTP mix into +0.5
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-c:v", "copy", "-af", af,
                    "-c:a", "aac_at", "-b:a", "256k", "-ar", "48000", str(out)], check=True)
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    tp = float(r.stderr.rsplit("Peak:", 1)[1].split()[0])
    print(f"{out}  (was {m['input_i']} LUFS, true peak now {tp} dBFS)")
    if tp > -1:
        die(f"true peak {tp} dBFS is over -1: lower the target with --lufs")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        die(__doc__)
    cmd = a[0]
    if cmd == "analyze":
        analyze(a[1], a[2], float(a[a.index("--noise") + 1]) if "--noise" in a else -35)
    elif cmd == "words":
        w = words_on_cut(json.loads(Path(a[1]).read_text()), a[2])
        Path(a[1]).with_name("cut_transcript.json").write_text(json.dumps(w))
        print_lines(w)
    elif cmd == "loudnorm":
        loudnorm(a[1], float(a[a.index("--lufs") + 1]) if "--lufs" in a else -14.0)
    else:
        die(__doc__)
