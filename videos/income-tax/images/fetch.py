# Download the generated pictures. Usage: python3 fetch.py  (run inside this folder)
import json, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
items = json.load(open('prompts.json'))
urls = json.load(open('urls.json'))
pathlib.Path('png').mkdir(exist_ok=True)
def get(o):
    r = subprocess.run(['curl', '-sSf', '--retry', '3', '-o', 'png/' + o['file'], urls[str(o['n'])]])
    return None if r.returncode == 0 else o['n']
with ThreadPoolExecutor(8) as ex:
    failed = [x for x in ex.map(get, items) if x]
print('downloaded', len(items) - len(failed), 'failed', failed)
