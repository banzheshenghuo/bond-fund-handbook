#!/usr/bin/env python3
"""扫描仓库根目录的 html（排除 index.html），生成 manifest.json。

- name: 页面 <title> 的第一段（按 —/–/- 分隔）
- desc: <meta name="description">（可选）
- date: 该文件最后一次 git 提交日期（UTC）
"""
import glob, html, json, re, subprocess

def git_date(path):
    out = subprocess.run(
        ['git', 'log', '-1', '--format=%cs', '--', path],
        capture_output=True, text=True).stdout.strip()
    return out or '1970-01-01'

pages = []
for f in sorted(glob.glob('*.html')):
    if f == 'index.html':
        continue
    src = open(f, encoding='utf-8').read()
    t = re.search(r'<title>(.*?)</title>', src, re.S)
    title = html.unescape(t.group(1)).strip() if t else f
    name = re.split(r'\s*[—–]\s*', title)[0].strip() or title
    d = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', src)
    desc = html.unescape(d.group(1)).strip() if d else ''
    pages.append({'file': f, 'name': name, 'desc': desc, 'date': git_date(f)})

pages.sort(key=lambda p: p['date'], reverse=True)
manifest = {'pages': pages}
with open('manifest.json', 'w', encoding='utf-8') as fp:
    json.dump(manifest, fp, ensure_ascii=False, indent=2)
    fp.write('\n')
print(f"manifest.json: {len(pages)} pages")
for p in pages:
    print(f"  {p['date']}  {p['name']}  ({p['file']})")
