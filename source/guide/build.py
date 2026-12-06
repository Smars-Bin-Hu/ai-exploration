# Harness Guide -> the knowledge files of the M365 Copilot agent, as text-based A4 PDF (PDF only: in the pilot a DOCX copy lost every link).
# Run from anywhere:  python3 source/guide/build.py [name ...]     (no names: every page of the Guide)
# Needs pandoc, Google Chrome, and playwright-core from ~/Developer/smarshu.com.
# Input:  the Guide's source in the guide repository ($GUIDE_REPO_DIR, default ~/Developer/copilot-agentic-harness-guide), at the commit
#         in GUIDE_REF, read with `git archive` (its working tree is never touched): source/pages/<name>.md, source/img/, source/fig/.
#         How a page is written: source/RULES.md there. The course links of a page come from courses.txt here.
# Output: AI Exploration/2 Ask the Harness Guide/Knowledge/pdf/<file>.pdf; previews in source/guide/_pages/<name>/.
# Exit 1 when a check fails. The checks of the text (citations, headings, words) run in the guide repository; here: pictures load,
# every course PDF exists, and the totals fit the M365 limits.
import os, re, sys, json, glob, shutil, subprocess, tarfile, io

H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H))
KNOWLEDGE = os.path.join(ROOT, 'AI Exploration', '2 Ask the Harness Guide', 'Knowledge')
OUT = {'pdf': os.path.join(KNOWLEDGE, 'pdf')}
GUIDE_REPO = os.path.expanduser(os.environ.get('GUIDE_REPO_DIR', '~/Developer/copilot-agentic-harness-guide'))
GUIDE_REF = open(os.path.join(H, 'GUIDE_REF'), encoding='utf-8').read().split()[0]
HARNESS_REPO = 'https://github.com/Smars-Bin-Hu/copilot-agentic-harness'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
# totals: at most 50 knowledge files (the M365 OneDrive limit) and 800 pages (M365 recommends 300; the person decided on 2026-11-19
# to keep 577 pages for now, and on 2026-12-06 raised the limit to 800 for 1.9.8; to be checked against retrieval in the company test)
MAX_FILES, MAX_PAGES = 50, 800
SRC = os.path.join(H, '_src')  # the Guide's source/ folder the build reads; use_worktree() points it at a working tree

def use_worktree(guide_root):
    """Build from the guide repository's working tree instead of GUIDE_REF (its scripts/generate.py does, to fit a page to its budget)."""
    global SRC
    SRC = os.path.join(guide_root, 'source')

def export():
    """Copy source/ of the guide repository at GUIDE_REF into _src/."""
    r = subprocess.run(['git', '-C', GUIDE_REPO, 'archive', '--format=tar', GUIDE_REF, 'source'], capture_output=True)
    if r.returncode: raise SystemExit(f'cannot read {GUIDE_REF} in {GUIDE_REPO}: {r.stderr.decode().strip()} (pull the guide repository, or set GUIDE_REPO_DIR)')
    tmp = os.path.join(H, '_export')
    shutil.rmtree(tmp, ignore_errors=True); shutil.rmtree(SRC, ignore_errors=True)
    tarfile.open(fileobj=io.BytesIO(r.stdout)).extractall(tmp)
    shutil.move(os.path.join(tmp, 'source'), SRC); shutil.rmtree(tmp)

def courses():
    """courses.txt: <page> | <course title> | AI Exploration > 3 Courses > ... > <file>.pdf"""
    out = {}
    for line in open(os.path.join(H, 'courses.txt'), encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            page, title, place = [s.strip() for s in line.split('|')]
            out.setdefault(page, []).append((title, place))
    return out

def parse(path):
    text = open(path, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m: raise SystemExit(f'{path}: no front matter')
    meta = {}
    for line in m.group(1).splitlines():
        if ':' in line:
            k, v = line.split(':', 1); meta[k.strip()] = v.strip()
    meta['courses'] = courses().get(os.path.splitext(os.path.basename(path))[0], [])
    return meta, text[m.end():]

def gh(tag, ref):
    path, _, lines = ref.partition('#')
    return f'{HARNESS_REPO}/blob/{tag}/{path}' + (f'#{lines}' if lines else ''), path + (' ' + lines.replace('L', 'lines ', 1).replace('-L', '–') if lines else '')

def expand(meta, body):
    """{src:path#L1-L9} -> a visible, linked code location next to the claim; then the closing sections with full URLs written out,
    because an agent reading the text sees the words, not the link behind them."""
    tag, refs = meta['harness_tag'], []
    def one(m):
        ref = m.group(1).strip()
        if ref not in refs: refs.append(ref)
        url, label = gh(tag, ref)
        return f'(code: [{label}]({url}))'
    body = re.sub(r'\{src:([^}]+)\}', one, body)
    tail = [f'\n\n## {meta["subject"]}: code locations\n',
            f'All code locations are in the harness repository at version {tag} ({HARNESS_REPO}/tree/{tag}).\n']
    if meta['layer'] in ('reference', 'history'):  # hundreds of locations: the URL pattern once in visible text, then the path and lines of each
        tail.append(f'Every location below is at `{HARNESS_REPO}/blob/{tag}/<path>#L<a>-L<b>`: the path, then its first and last line '
                    f'(a location with no lines is the whole file).\n')
        tail.append('; '.join(gh(tag, r)[1] for r in refs) + '.')
    else:
        for r in refs:
            url, label = gh(tag, r); tail.append(f'- {label}: {url}')
    if meta['courses']:
        tail.append(f'\n\n## {meta["subject"]}: courses to learn more\n')
        for t, u in meta['courses']: tail.append(f'- {t}: {u}')
    head = f'# {meta["title"]}\n\nHarness Guide · harness version {tag} · {meta["layer"]}\n\n'
    return head + body.strip() + '\n' + '\n'.join(tail) + '\n', refs

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode: raise SystemExit(f'{cmd[0]} failed:\n{r.stderr}')
    return r.stdout

def to_pdf(name, html_path, pdf_path, pages_dir):
    os.makedirs(pages_dir, exist_ok=True)
    for f in os.listdir(pages_dir): os.remove(os.path.join(pages_dir, f))
    js = os.path.join(H, '_build', name + '.mjs')
    open(js, 'w').write(f'''import {{ createRequire }} from 'node:module';
const {{ chromium }} = createRequire(process.env.HOME + '/Developer/smarshu.com/package.json')('playwright-core');
const b = await chromium.launch({{ executablePath: {json.dumps(CHROME)}, headless: true }});
const p = await b.newPage({{ viewport: {{ width: 900, height: 1200 }}, deviceScaleFactor: 1.5 }});
await p.goto('file://' + {json.dumps(html_path)}); await p.evaluate(() => document.fonts.ready);
await p.waitForFunction(() => [...document.images].every(i => i.complete));
const broken = await p.$$eval('img', ims => ims.filter(i => !i.naturalWidth).map(i => i.getAttribute('src')));
const buf = await p.pdf({{ path: {json.dumps(pdf_path)}, format: 'A4', printBackground: true, margin: {{ top: '18mm', bottom: '18mm', left: '18mm', right: '18mm' }},
  displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font:8px Arial;color:#9a9a96;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span>Harness Guide</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>' }});
const pages = (buf.toString('latin1').match(/\\/Type\\s*\\/Page[^s]/g) || []).length;
await p.screenshot({{ path: {json.dumps(pages_dir)} + '/full.png', fullPage: true }});
console.log('REPORT ' + JSON.stringify({{ broken, pages }}));
await b.close();''')
    out = run(['node', js])
    return json.loads(out.split('REPORT ', 1)[1].splitlines()[0])

def check(meta, layout):
    p = []
    if layout['broken']: p.append(f'pictures not loaded: {", ".join(layout["broken"])}')
    for t, u in meta['courses']:
        if not os.path.exists(os.path.join(ROOT, *[s.strip() for s in u.split('>')])): p.append(f'course file does not exist: {u}')
    return p

def build(name):
    src = os.path.join(SRC, 'pages', name + '.md')
    meta, body = parse(src)
    md, refs = expand(meta, body)
    os.makedirs(os.path.join(H, '_build'), exist_ok=True)
    mdx = os.path.join(H, '_build', name + '.md'); open(mdx, 'w', encoding='utf-8').write(md)
    html_path = os.path.join(H, '_build', name + '.html')
    run(['pandoc', mdx, '-f', 'markdown', '-t', 'html5', '-s', '--css', os.path.join(H, 'style.css'), '--embed-resources',
         '--resource-path', SRC, '--metadata', f'title={meta["title"]}', '--metadata', 'pagetitle=' + meta['title'], '-o', html_path,
         '--variable', 'title='])  # the title is written as the first heading by expand()
    for d in OUT.values(): os.makedirs(d, exist_ok=True)
    pdf = os.path.join(OUT['pdf'], meta['file'] + '.pdf')
    layout = to_pdf(name, html_path, pdf, os.path.join(H, '_pages', name))
    return meta, layout, check(meta, layout)

def main(names):
    export()
    every = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(SRC, 'pages', '*.md')))
    unknown = sorted(set(courses()) - set(every))
    if unknown: raise SystemExit(f'courses.txt names pages the Guide does not have at {GUIDE_REF}: {", ".join(unknown)}')
    names = names or every
    total_pages, bad, made = 0, [], set()
    for n in names:
        meta, layout, probs = build(n)
        total_pages += layout['pages']; made.add(meta['file'] + '.pdf')
        print(f'{n}: {layout["pages"]} pages -> {meta["file"]}.pdf' + ('' if not probs else f'  FAIL ({len(probs)})'))
        bad += [f'{n}: {p}' for p in probs]
    files = sorted(os.path.basename(p) for p in glob.glob(os.path.join(OUT['pdf'], '*.pdf')))
    if names == every:
        stray = [f for f in files if f not in made]
        if stray: bad.append(f'PDFs no page made (delete them): {", ".join(stray)}')
    if len(files) > MAX_FILES: bad.append(f'{len(files)} knowledge files (max {MAX_FILES})')
    if names == every and total_pages > MAX_PAGES: bad.append(f'{total_pages} pages in all (max {MAX_PAGES})')
    if bad:
        print(f'\nFAIL: {len(bad)} problem(s)'); [print('  -', p) for p in bad]; sys.exit(1)
    print(f'All checks passed. {len(files)} knowledge files, Guide {GUIDE_REF}.')

if __name__ == '__main__':
    main(sys.argv[1:])
