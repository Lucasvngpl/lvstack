"""Cut Lucas out of a clip as an HEVC-alpha .mov, to sit above a panel (REFERENCE.md "Panel behind the head").

Usage: python3 cutout.py <clip> <start seconds> <duration> <out.mov>
Output is a silent, upright 1080x1920 frame: addOverlay x 0.5, y 0.5, scale 1, at the same moment of the take.
"""
import subprocess, sys, tempfile
from pathlib import Path


def run(*cmd):
    subprocess.run([str(c) for c in cmd], check=True)


def main(clip, start, dur, out):
    info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,color_transfer',
                           '-of', 'default=nk=1:nw=1', clip], check=True, capture_output=True, text=True).stdout.split()
    if any(t in ('arib-std-b67', 'smpte2084') for t in info):
        sys.exit('HDR clip: convert it to SDR with avconvert first, or the cut-out will not match the take under it.')
    fps = next(t for t in info if '/' in t)
    with tempfile.TemporaryDirectory() as tmp:
        frames, masks = Path(tmp, 'frames'), Path(tmp, 'masks')
        frames.mkdir(), masks.mkdir()
        run('ffmpeg', '-v', 'error', '-ss', start, '-t', dur, '-i', clip,
            '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920', '-r', fps, frames / '%05d.png')
        run('swift', Path(__file__).with_name('person_mask.swift'), frames, masks)
        run('ffmpeg', '-v', 'error', '-y', '-framerate', fps, '-i', frames / '%05d.png', '-framerate', fps, '-i', masks / '%05d.png',
            '-filter_complex', '[1:v]format=gray[m];[0:v][m]alphamerge,format=bgra', '-c:v', 'hevc_videotoolbox',
            '-alpha_quality', '0.9', '-b:v', '20M', '-tag:v', 'hvc1', out)


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
