# python test/audio.py [video.mp4 ...]: fails if a film has no audio track, is silent, or its sound stops well before the picture. Without arguments, checks every film in the portfolio. Needs ffmpeg.
import re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

QUIET = -35  # dB, mean level; the published films sit around -17

def problem(path):
    info = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,duration', '-of', 'csv=p=0', str(path)], capture_output=True, text=True)
    if info.returncode:
        return 'cannot be read'
    length = {}
    for line in info.stdout.splitlines():
        kind, _, seconds = line.strip().partition(',')
        if kind in ('video', 'audio'):
            length.setdefault(kind, float(seconds) if re.fullmatch(r'[\d.]+', seconds) else 0)
    if 'audio' not in length:
        return 'has no audio track'
    if length['audio'] < length.get('video', 0) - 1.5:
        return f"sound stops at {length['audio']:.1f} s of {length['video']:.1f} s"
    out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-map', '0:a:0', '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True, errors='replace').stderr
    mean = re.search(r'mean_volume: (-?[\d.]+|-inf) dB', out)
    if not mean or float(mean[1]) < QUIET:
        return f"is silent (mean level {mean[1] if mean else 'unknown'} dB)"

if __name__ == '__main__':
    films = [Path(f) for f in sys.argv[1:]] or sorted((Path(__file__).parent.parent / 'assets').rglob('*.mp4'))
    with ThreadPoolExecutor(4) as pool:
        bad = [f'{film} {why}' for film, why in zip(films, pool.map(problem, films)) if why]
    if bad or not films:
        sys.exit('\n'.join(bad) or 'no films found')
    print(len(films), 'films with sound')
