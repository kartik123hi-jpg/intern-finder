#!/usr/bin/env python3
"""Inline the question data into src/app.html and write index.html (one offline file)."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent
app = (root / 'src' / 'app.html').read_text(encoding='utf-8')
data = []
for name in ['rw_m1.js', 'rw_m2.js', 'math_m1.js', 'math_m2.js']:
    f = root / 'src' / 'data' / name
    if not f.exists():
        sys.exit(f'missing {f}')
    data.append(f.read_text(encoding='utf-8'))
out = app.replace('/*DATA*/', '\n'.join(data))
emoji = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]')
bad = sorted(set(emoji.findall(out)))
if bad:
    sys.exit('emoji/symbol characters found: ' + ' '.join(bad))
(root / 'index.html').write_text(out, encoding='utf-8')
print('wrote', root / 'index.html', len(out), 'bytes')
desk = root / 'desktop' / 'app'
if desk.is_dir():
    (desk / 'index.html').write_text(out, encoding='utf-8')
    print('copied to', desk / 'index.html')
