"""Trim a local SDR clip with an unambiguous soundtrack (Video Creator Lite 1.1.0)."""
import argparse
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def seconds(value):
    try:
        t = float(value)
        return t if math.isfinite(t) and t > 0 else None
    except (ValueError, TypeError):
        return None


def inspect(path):
    meta = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-protocol_whitelist', 'file', '-show_entries',
        'stream=codec_type,codec_name,duration,start_time:format=duration:'
        'stream_disposition=default,attached_pic:stream_tags=language', '-of', 'json', str(path)]))
    streams = meta.get('streams', [])
    video = next((s for s in streams if s['codec_type'] == 'video'
                  and not s.get('disposition', {}).get('attached_pic')), None)
    if not video:
        raise ValueError('No moving video stream.')
    length = seconds(video.get('duration')) or seconds(meta.get('format', {}).get('duration'))
    if length is None:
        raise ValueError('Could not measure the video duration.')
    return length, video, [s for s in streams if s['codec_type'] == 'audio']


def language(stream):
    code = str(stream.get('tags', {}).get('language', '')).lower()
    return code if re.fullmatch('[a-z]{3}', code) else 'und'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', nargs='?', type=Path)
    parser.add_argument('--start', type=float)
    parser.add_argument('--end', type=float)
    parser.add_argument('--audio-track', type=int, help='Audio number, starting at 1')
    parser.add_argument('--list-audio', action='store_true', help='Inspect tracks only')
    a = parser.parse_args()
    src = a.source.resolve(strict=True)
    if not src.is_file():
        parser.error('Choose a local video file.')
    duration, _, audio = inspect(src)
    defaults = [i for i, t in enumerate(audio, 1) if t.get('disposition', {}).get('default')]
    labels = ', '.join(f"{i} ({language(t)}{' default' if i in defaults else ''})"
                       for i, t in enumerate(audio, 1)) or 'no audio'
    if a.list_audio:
        if any(v is not None for v in (a.destination, a.start, a.end, a.audio_track)):
            parser.error('Use only the source and --list-audio for inspection.')
        print('Audio tracks:', labels)
        return
    if a.destination is None or a.start is None or a.end is None:
        parser.error('Supply a destination, --start and --end.')
    if a.destination.is_symlink() or a.destination.exists():
        parser.error('Use a new output file.')
    dst = a.destination.resolve()
    if not dst.parent.is_dir() or dst.suffix.lower() != '.mp4':
        parser.error('Choose a new .mp4 filename in an existing folder.')
    if not 0 <= a.start < a.end <= duration:
        parser.error('Use start and end seconds inside the clip.')
    number = a.audio_track
    if number is not None and not 1 <= number <= len(audio):
        parser.error('Invalid --audio-track. Audio tracks: ' + labels)
    if number is None and len(audio) > 1:
        if len(defaults) != 1:
            parser.error('Choose --audio-track N. Audio tracks: ' + labels)
        number = defaults[0]
    elif number is None and audio:
        number = 1

    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-n', '-protocol_whitelist', 'file',
           '-i', str(src), '-map', '0:V:0']
    if number:
        lang = language(audio[number - 1])
        cmd += ['-map', f'0:a:{number - 1}', '-metadata:s:a:0', 'language=' + lang,
                '-c:a', 'aac', '-ac', '2', '-b:a', '96k']
    cmd += ['-map_metadata', '-1', '-map_chapters', '-1',
            '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2', '-c:v', 'libx264', '-threads', '4',
            '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-movflags', '+faststart']
    expected = a.end - a.start
    with tempfile.TemporaryDirectory(dir=dst.parent) as td:
        tmp = Path(td) / 'cut.mp4'
        subprocess.run(cmd + ['-ss', str(a.start), '-t', str(expected), '-crf', '18', str(tmp)], check=True)
        actual, v, tracks = inspect(tmp)
        if v['codec_name'] != 'h264' or abs(actual - expected) > 0.16 or len(tracks) != int(bool(number)):
            parser.error('Video length, format or audio count did not match.')
        if number:
            sound = tracks[0]
            t = seconds(sound.get('duration'))
            offset = float(sound.get('start_time', 'nan'))
            if (t is None or abs(t - expected) > 0.16 or not abs(offset) <= 0.16
                    or language(sound) != lang or sound['codec_name'] != 'aac'):
                parser.error('Audio timing or language tag did not match. Check the chosen track.')
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-xerror', '-i', str(tmp),
                        '-map', '0:v:0', '-map', '0:a?', '-f', 'null', '-'], check=True)
        with tmp.open('rb') as r, dst.open('xb') as w:
            shutil.copyfileobj(r, w)
    print(dst.name, dst.stat().st_size, 'bytes', round(actual, 3), 'seconds', 'audio' if number else 'silent')
    if number:
        print('Selected audio track', number, 'of', len(audio), '(' + lang + ')')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit('Export failed. Check FFmpeg, paths and source media. ' + str(exc))
