#!/usr/bin/env python3
"""Move the {src:path#La-Lb} citations of the Harness Guide pages from one harness ref to another.

  python3 source/guide/reference/repin.py --from 1.8.3 --to 731539ee [--pages <files...>] [--dry-run] [--accept-edited-inside] --report <path>
  python3 source/guide/reference/repin.py --left <dir of the report>/repin-unmapped.json [--pages <files...>]   (exit 1 while listed citations remain)

For every page whose front matter `harness_tag:` equals --from:
  - the path follows renames (git diff -M --name-status from to);
  - the lines follow the unified diff of the file (git diff -U0 from to): a line outside every changed hunk moves by the
    size of the hunks above it; a line inside a changed hunk has no new line;
  - a range maps only when every line of it is unchanged and the mapped range has the same length;
  - a range that touches changed lines is searched by its old text: exactly one exact match in the new file is used,
    anything else is NOT guessed, and the citation is left as it is and listed in the report;
  - a citation with a path only is kept (or moved to the new path) when the file exists at --to.
Mapped citations are rewritten in place; every processed page gets `harness_tag: <to>`. The harness repo is only read
(`git show`, `git diff`), never checked out. Only {src:...} references and the harness_tag line of a page are touched.
Python 3 standard library only.
"""
import argparse, glob, json, os, re, subprocess, sys

DEFAULT_REPO = os.path.expanduser('~/Developer/DE-agentic-harness')
PAGES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pages')
SRC = re.compile(r'\{src:([^}]*)\}')
REF = re.compile(r'([^#]+)(?:#L(\d+)(?:-L(\d+))?)?')
HUNK = re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@')


class Git:
    """Read-only access to one repo; everything is cached because a page set cites the same files thousands of times."""

    def __init__(self, repo):
        self.repo, self._text, self._hunks = repo, {}, {}

    def run(self, *args):
        r = subprocess.run(['git', '-C', self.repo, '-c', 'core.quotepath=off', *args], capture_output=True)
        if r.returncode:
            raise RuntimeError(f'git {" ".join(args)}: {r.stderr.decode("utf-8", "replace").strip()}')
        return r.stdout

    def resolve(self, ref):
        return self.run('rev-parse', '--verify', ref + '^{commit}').decode().strip()

    def lines(self, ref, path):
        """Lines of path at ref (no trailing empty element for a final newline), or None when the file does not exist."""
        key = (ref, path)
        if key not in self._text:
            r = subprocess.run(['git', '-C', self.repo, 'show', f'{ref}:{path}'], capture_output=True)
            if r.returncode:
                self._text[key] = None
            else:
                parts = r.stdout.decode('utf-8', 'replace').split('\n')
                if parts and parts[-1] == '':
                    parts.pop()
                self._text[key] = parts
        return self._text[key]

    def name_status(self, a, b):
        """{old path: (status letter, new path or None)} for the files that differ, renames followed."""
        out = self.run('diff', '-M', '--name-status', '-z', a, b).decode('utf-8', 'replace').split('\0')
        res, i = {}, 0
        while i < len(out) and out[i]:
            st = out[i][0]
            if st in 'RC':
                res[out[i + 1]] = ('R' if st == 'R' else 'M', out[i + 2]); i += 3
            else:
                res[out[i + 1]] = (st, out[i + 1] if st != 'D' else None); i += 2
        return res

    def hunks(self, a, b, old, new):
        """[(old_start, old_count, new_start, new_count)] from `git diff -U0`; None for a binary file."""
        key = (a, b, old, new)
        if key not in self._hunks:
            out = self.run('diff', '-U0', '-M', '--no-color', '--no-ext-diff', a, b, '--', *dict.fromkeys([old, new])).decode('utf-8', 'replace')
            hs = []
            if re.search(r'^Binary files .* differ$', out, re.M):
                hs = None
            else:
                for line in out.split('\n'):
                    m = HUNK.match(line)
                    if m:
                        os_, oc, ns, nc = m.groups()
                        hs.append((int(os_), 1 if oc is None else int(oc), int(ns), 1 if nc is None else int(nc)))
            self._hunks[key] = hs
        return self._hunks[key]


def map_line(hunks, n):
    """Old line n -> new line, or None when the line is inside a changed hunk."""
    delta = 0
    for os_, oc, ns, nc in hunks:
        last = os_ + oc - 1 if oc else os_  # an insertion (oc == 0) sits after old line os_
        if oc and os_ <= n <= last:
            return None
        if n > last:
            delta += nc - oc
        else:
            break
    return n + delta


def changed_span(hunks, a, b):
    """New-file span (first, last) of the hunks that overlap old lines a..b, for the person who fixes the citation by hand."""
    spans = []
    for os_, oc, ns, nc in hunks:
        if oc and os_ <= b and os_ + oc - 1 >= a:
            spans.append((ns, max(ns, ns + nc - 1)))
    return (min(s[0] for s in spans), max(s[1] for s in spans)) if spans else None


def find_block(new_lines, block):
    """Start lines (1-based) where the exact lines of block occur in new_lines."""
    n, hits = len(block), []
    if n == 0:
        return hits
    for i in range(len(new_lines) - n + 1):
        if new_lines[i] == block[0] and new_lines[i:i + n] == block:
            hits.append(i + 1)
    return hits


class Outcome:
    def __init__(self, kind, ref=None, why='', detail=''):
        self.kind, self.ref, self.why, self.detail = kind, ref, why, detail  # kind: unchanged moved renamed unmapped


def fmt_ref(path, a, b, was_range):
    if a is None:
        return path
    return f'{path}#L{a}-L{b}' if was_range else f'{path}#L{a}'


def map_one(git, frm, to, status, inner, frm_label=None, accept_inside=False):
    """Outcome for the text between `{src:` and `}`."""
    m = REF.fullmatch(inner.strip())
    if not m:
        return Outcome('unmapped', why='malformed citation')
    path, a, b = m.group(1), m.group(2), m.group(3)
    was_range = b is not None
    a = int(a) if a else None
    b = int(b) if b else a
    if a is not None and (b < a or a < 1):
        return Outcome('unmapped', why='malformed line range')
    old_lines = git.lines(frm, path)
    if old_lines is None:
        return Outcome('unmapped', why=f'file did not exist at {frm_label or frm}')
    st, new_path = status.get(path, ('=', path))
    if st == 'D':
        return Outcome('unmapped', why='file deleted')
    renamed = new_path != path
    new_lines = git.lines(to, new_path)
    if new_lines is None:
        return Outcome('unmapped', why=f'file does not exist at {to}')
    if a is None:
        return Outcome('renamed' if renamed else 'unchanged', fmt_ref(new_path, None, None, False))
    if a > len(old_lines) or b > len(old_lines):
        return Outcome('unmapped', why=f'cited lines are past the end of the file at {frm_label or frm} ({len(old_lines)} lines)')
    hunks = git.hunks(frm, to, path, new_path) if st != '=' else []
    if hunks is None:  # binary: nothing to map
        return Outcome('unmapped', why='lines changed (binary file)')
    lo, hi = map_line(hunks, a), map_line(hunks, b)
    touched = [n for n in range(a, b + 1) if map_line(hunks, n) is None]
    if lo is not None and hi is not None and not touched and hi - lo == b - a:
        kind = 'renamed' if renamed else ('unchanged' if lo == a else 'moved')
        return Outcome(kind, fmt_ref(new_path, lo, hi, was_range))
    if accept_inside and lo is not None and hi is not None and hi - lo == b - a:  # optional: edited inside, ends and length unchanged
        return Outcome('renamed' if renamed else ('unchanged' if lo == a else 'moved'), fmt_ref(new_path, lo, hi, was_range), detail='edited inside the range')
    # the range touches changed lines (or has lines inserted inside): look for its old text, exactly
    block = old_lines[a - 1:b]
    hits = find_block(new_lines, block)
    first = next((l.strip() for l in block if l.strip()), '')
    if len(hits) == 1 and any(l.strip() for l in block):
        s = hits[0]
        return Outcome('renamed' if renamed else 'moved', fmt_ref(new_path, s, s + b - a, was_range), detail='found by its old text')
    if len(hits) > 1:
        return Outcome('unmapped', why=f'ambiguous: the old text occurs {len(hits)} times in the new file', detail=first)
    if lo is not None and hi is not None:  # both ends survive: the code is still there, edited inside
        return Outcome('unmapped', why='lines changed inside the range, both ends unchanged', detail=f'{first} [range now L{lo}-L{hi}]')
    span = changed_span(hunks, a, b)
    where = (f' [changed at new L{span[0]}' + (f'-L{span[1]}' if span[1] != span[0] else '') + ']') if span else ''
    return Outcome('unmapped', why='lines changed', detail=first + where)


def front_tag(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None, None
    t = re.search(r'^harness_tag:[ \t]*(.*?)[ \t]*$', m.group(1), re.M)
    return (t.group(1) if t else None), m


def process_page(git, frm, to, frm_label, to_label, status, path, dry_run, stats, unmapped, cited, accept_inside=False):
    with open(path, encoding='utf-8', newline='') as f:
        text = f.read()
    tag, fm = front_tag(text)
    if tag != frm_label:
        return f'harness_tag is {tag!r}, not {frm_label!r}'
    head, body = text[:fm.end()], text[fm.end():]
    seen = {}
    page_stats = {'unchanged': 0, 'moved': 0, 'renamed': 0, 'unmapped': 0, 'found by old text': 0, 'path only': 0}

    def one(m):
        inner = m.group(1)
        out = git_map(inner)
        cited.add(inner.partition('#')[0].strip())
        stats_add(out, inner)
        return '{src:' + out.ref + '}' if out.ref and out.kind != 'unchanged' else m.group(0)

    def git_map(inner):
        if inner not in seen:
            seen[inner] = map_one(git, frm, to, status, inner, frm_label, accept_inside)
        return seen[inner]

    def stats_add(out, inner):
        for d in (stats, page_stats):
            d[out.kind] += 1
            if out.detail == 'found by its old text':
                d['found by old text'] += 1
            if '#' not in inner:
                d['path only'] += 1
        if out.kind == 'unmapped':
            unmapped.setdefault(os.path.basename(path), {}).setdefault(inner, [out, 0])[1] += 1

    new_body = SRC.sub(one, body)
    new_head = re.sub(r'^(harness_tag:[ \t]*).*?([ \t]*)$', lambda m: m.group(1) + to_label + m.group(2), head, count=1, flags=re.M)
    if not dry_run and (new_head + new_body) != text:
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(new_head + new_body)
    return page_stats


def esc(s):
    return s.replace('|', '\\|').replace('`', "'").replace('\n', ' ')


def render_report(frm, to, frm_sha, to_sha, stats, unmapped, skipped, renamed_files, deleted_files, dry_run, page_stats):
    seen = sum(stats[k] for k in ('unchanged', 'moved', 'renamed', 'unmapped'))
    uniq = sum(len(v) for v in unmapped.values())
    L = [f'# Repin report: {frm} to {to}', '',
         f'- From: `{frm}` ({frm_sha[:12]}). To: `{to}` ({to_sha[:12]}).',
         f'- Mode: {"dry run, no page was changed" if dry_run else "pages rewritten in place; harness_tag set to " + to + " on every processed page"}.',
         f'- Pages processed: {len(page_stats)}. Pages skipped: {len(skipped)}.', '',
         '## Totals', '', '| Citations | Count |', '| --- | ---: |',
         f'| seen | {seen} |',
         f'| mapped, unchanged | {stats["unchanged"]} |',
         f'| mapped, moved | {stats["moved"]} (of which {stats["found by old text"]} found by matching the old text) |',
         f'| mapped, renamed file | {stats["renamed"]} |',
         f'| unmapped, left as they are | {stats["unmapped"]} ({uniq} distinct per page) |',
         f'| (path only, no lines, included above) | {stats["path only"]} |', '']
    why = {}
    for v in unmapped.values():
        for out, c in v.values():
            k = re.sub(r'\d+', 'N', out.why.split(':')[0].split(' at ')[0])
            why[k] = why.get(k, 0) + c
    if why:
        L += ['Unmapped by reason:', ''] + [f'- {k}: {n}' for k, n in sorted(why.items(), key=lambda x: -x[1])] + ['']
    if skipped:
        L += ['## Pages skipped', ''] + [f'- `{p}`: {why}' for p, why in sorted(skipped.items())] + ['']
    L += ['## Files renamed in the range that the pages cite', '']
    L += [f'- `{a}` to `{b}`' for a, b in sorted(renamed_files)] or ['None.']
    L += ['', '## Files deleted in the range that the pages cite', '']
    L += [f'- `{p}`' for p in sorted(deleted_files)] or ['None.']
    L += ['', '## Unmapped citations by page', '',
          'These are left as written in the page, so `check.py` flags the ones that no longer exist at the new ref; the others '
          '(lines changed) still pass `check.py` but may point at the wrong lines: a person must fix every one.', '']
    if not unmapped:
        L += ['None.']
    for p in sorted(unmapped):
        n = sum(c for _, c in unmapped[p].values())
        L += [f'### {p}', '', f'{n} unmapped ({len(unmapped[p])} distinct).', '',
              '| Citation | Why | First line of the old text |', '| --- | --- | --- |']
        for inner, (out, c) in unmapped[p].items():
            L.append(f'| `{esc(inner)}`{f" x{c}" if c > 1 else ""} | {esc(out.why)} | {esc(out.detail)[:200]} |')
        L.append('')
    return '\n'.join(L) + '\n'


def repin(repo, frm, to, pages, dry_run=False, accept_inside=False):
    """Returns (report text, stats, unmapped). `pages` is a list of file paths."""
    git = Git(repo)
    frm_sha, to_sha = git.resolve(frm), git.resolve(to)
    status = git.name_status(frm_sha, to_sha)
    stats = {'unchanged': 0, 'moved': 0, 'renamed': 0, 'unmapped': 0, 'found by old text': 0, 'path only': 0}
    unmapped, skipped, page_stats, cited = {}, {}, {}, set()
    for p in pages:
        r = process_page(git, frm_sha, to_sha, frm, to, status, p, dry_run, stats, unmapped, cited, accept_inside)
        if isinstance(r, str):
            skipped[os.path.basename(p)] = r
        else:
            page_stats[os.path.basename(p)] = r
    renamed_files = sorted((a, v[1]) for a, v in status.items() if v[0] == 'R' and a in cited)
    deleted_files = sorted(a for a, v in status.items() if v[0] == 'D' and a in cited)
    return render_report(frm, to, frm_sha, to_sha, stats, unmapped, skipped, renamed_files, deleted_files, dry_run, page_stats), stats, unmapped


UNMAPPED_JSON = 'repin-unmapped.json'


def unmapped_entries(unmapped):
    return [{'page': p, 'citation': inner, 'reason': out.why, 'old_first_line': out.detail, 'times': c}
            for p in sorted(unmapped) for inner, (out, c) in unmapped[p].items()]


def left(json_path, pages):
    """The listed citations whose exact `{src:...}` string is still in its page: {page: [entry]}. A fixed citation is gone from the page."""
    with open(json_path, encoding='utf-8') as f:
        entries = json.load(f)
    by_name = {os.path.basename(p): p for p in pages}
    texts, res = {}, {}
    for e in entries:
        p = by_name.get(e['page'])
        if p is None:
            continue
        if p not in texts:
            with open(p, encoding='utf-8', newline='') as f:
                texts[p] = f.read()
        if '{src:' + e['citation'] + '}' in texts[p]:
            res.setdefault(e['page'], []).append(e)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--from', dest='frm', help='ref the pages are pinned to now (harness_tag)')
    ap.add_argument('--to', help='ref to pin to')
    ap.add_argument('--pages', nargs='*', help='page files (default: every source/guide/pages/*.md)')
    ap.add_argument('--dry-run', action='store_true', help='write only the report')
    ap.add_argument('--report', help='markdown report path; repin-unmapped.json is written next to it')
    ap.add_argument('--accept-edited-inside', action='store_true', help='also map a range whose ends are unchanged and whose length is the same although lines inside were edited (default: list it for a person)')
    ap.add_argument('--left', metavar='REPORT.JSON', help='list, per page, the citations of repin-unmapped.json that are still in the page; exit 1 if any')
    ap.add_argument('--repo', default=DEFAULT_REPO, help='harness repository (only read)')
    a = ap.parse_args(argv)
    if not a.left and not (a.frm and a.to and a.report):
        ap.error('--from, --to and --report are required (or use --left)')
    pages = [p if os.path.exists(p) else os.path.join(PAGES_DIR, p) for p in a.pages] if a.pages else sorted(glob.glob(os.path.join(PAGES_DIR, '*.md')))
    missing = [p for p in pages if not os.path.exists(p)]
    if missing:
        sys.exit('no such page: ' + ', '.join(missing))
    if a.left:
        res = left(a.left, pages)
        for page in sorted(res):
            print(f'{page}: {len(res[page])} left')
            for e in res[page]:
                print(f'  {{src:{e["citation"]}}}  [{e["reason"]}] {e["old_first_line"][:100]}')
        total = sum(len(v) for v in res.values())
        print(f'{total} listed citations still in {len(res)} pages')
        sys.exit(1 if total else 0)
    text, stats, unmapped = repin(a.repo, a.frm, a.to, pages, a.dry_run, a.accept_edited_inside)
    os.makedirs(os.path.dirname(os.path.abspath(a.report)), exist_ok=True)
    with open(a.report, 'w', encoding='utf-8') as f:
        f.write(text)
    with open(os.path.join(os.path.dirname(os.path.abspath(a.report)), UNMAPPED_JSON), 'w', encoding='utf-8') as f:
        json.dump(unmapped_entries(unmapped), f, ensure_ascii=False, indent=1)
    seen = sum(stats[k] for k in ('unchanged', 'moved', 'renamed', 'unmapped'))
    print(f'seen {seen}: unchanged {stats["unchanged"]}, moved {stats["moved"]}, renamed {stats["renamed"]}, unmapped {stats["unmapped"]}; report: {a.report}')


if __name__ == '__main__':
    main()
