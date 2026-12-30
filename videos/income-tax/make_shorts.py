# Makes vertical 1080x1920 Shorts from the drawings and voiceover.
# Run from this folder:  python3 make_shorts.py
import difflib, json, pathlib, re, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

# (file name, headline, first words, last words)
SHORTS = [
    ('1-whiskey-tax', 'THE TAX THAT SPARKED A REVOLT', "It's 1791.", 'on his wallet.'),
    ('2-they-taxed-your-watch', 'THEY EVEN TAXED YOUR WATCH', 'For most Americans in the', 'look very hard.'),
    ('3-769-a-year', '$769 FOR A WHOLE YEAR', 'In 1901, a large', 'might call fun.'),
    ('4-your-paycheck', 'WHY TAX LEAVES YOUR PAY FIRST', 'In 1939, only about', 'tax on the many.'),
]
AUDIO = 'voiceover-full-youtube.mp3'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())

# Script words (correct spelling) with times taken from the speech-to-text pass.
script = []
for block in open('captions.srt').read().strip().split('\n\n'):
    script += block.split('\n', 2)[2].split()
heard = json.load(open('shorts/words.json'))
times = [None] * len(script)
for i, j, n in difflib.SequenceMatcher(None, [norm(w) for w in script], [w for w, _ in heard],
                                       autojunk=False).get_matching_blocks():
    for k in range(n):
        times[i + k] = heard[j + k][1]
known = [i for i, t in enumerate(times) if t is not None]
for i in range(len(times)):
    if times[i] is None:  # spread unmatched words between their neighbours
        a = max((k for k in known if k < i), default=known[0])
        b = min((k for k in known if k > i), default=known[-1])
        times[i] = times[a] + (times[b] - times[a]) * ((i - a) / max(b - a, 1))

def find(phrase, after=0):
    p = [norm(w) for w in phrase.split()]
    for i in range(after, len(script) - len(p) + 1):
        if [norm(w) for w in script[i:i + len(p)]] == p:
            return i, i + len(p) - 1
    raise SystemExit('phrase not found: ' + phrase)

scenes = json.load(open('images/prompts.json'))
starts = [int(o['time'].split(':')[0]) * 60 + int(o['time'].split(':')[1]) for o in scenes]

def drawing(n):
    im = Image.open('images/png/' + scenes[n]['file']).convert('RGB')
    im = Image.eval(im, lambda v: 255 if v > 244 else v)
    box = im.convert('L').point(lambda v: 255 if v < 235 else 0).getbbox()
    im = im.crop(box)
    s = min(1020 / im.width, 820 / im.height)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)

def write(d, text, y, size, colour):
    font, lines = ImageFont.truetype(FONT, size), []
    for w in text.split():
        if lines and d.textlength(lines[-1] + ' ' + w, font=font) <= 940:
            lines[-1] += ' ' + w
        else:
            lines.append(w)
    for k, line in enumerate(lines):
        d.text((540, y + k * size * 1.2), line, font=font, fill=colour, anchor='ma')

pathlib.Path('shorts').mkdir(exist_ok=True)
for name, headline, first, last in SHORTS:
    i = find(first)[0]
    j = find(last, i)[1]
    begin = times[i] - 0.15
    end = times[j + 1] - 0.1 if j + 1 < len(script) else times[j] + 1.0
    chunks, cur = [], []  # captions of up to 4 words
    for k in range(i, j + 1):
        cur.append(k)
        if len(cur) == 4 or script[k][-1] in '.?!,' or k == j:
            chunks.append(cur)
            cur = []
    marks = {begin, end} | {times[c[0]] for c in chunks[1:]} | {t for t in starts if begin < t < end}
    marks = sorted(marks)
    with tempfile.TemporaryDirectory() as tmp:
        lines = []
        for f, (a, b) in enumerate(zip(marks, marks[1:])):
            n = max(k for k, t in enumerate(starts) if t <= a + 0.01)
            words = [c for c in chunks if times[c[0]] <= a + 0.01]
            words = words[-1] if words else chunks[0]
            page = Image.new('RGB', (1080, 1920), 'white')
            pic = drawing(n)
            page.paste(pic, ((1080 - pic.width) // 2, 920 - pic.height // 2))
            d = ImageDraw.Draw(page)
            write(d, headline, 220, 78, (220, 20, 20))
            write(d, ' '.join(script[k] for k in words), 1390, 70, 'black')
            page.save(f'{tmp}/{f:03}.png')
            lines += [f"file '{tmp}/{f:03}.png'", f'duration {b - a:.3f}']
        lines.append(lines[-2])
        pathlib.Path(tmp, 'list.txt').write_text('\n'.join(lines))
        out = f'shorts/{name}.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt',
            '-ss', f'{begin:.3f}', '-t', f'{end - begin:.3f}', '-i', AUDIO, '-vf', 'fps=30,format=yuv420p',
            '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-t', f'{end - begin:.3f}',
            '-movflags', '+faststart', out], check=True)
        print(out, f'{end - begin:.1f}s', f'from {begin:.1f}')
