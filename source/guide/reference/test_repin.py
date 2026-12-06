#!/usr/bin/env python3
"""Tests for repin.py. Builds a tiny git repo with two commits (v1, v2) and runs the real repin on pages that cite it.

  python3 source/guide/reference/test_repin.py

The expected line numbers are not typed in: they are looked for in the files of the repo (the position of the old text in v2).
"""
import json, os, re, shutil, subprocess, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repin


def rd(path):
    with open(path) as f:
        return f.read()


def L(prefix, n):
    return [f'{prefix} line {i}' for i in range(1, n + 1)]


class RepinTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='repin-test-')
        cls.repo = os.path.join(cls.tmp, 'harness')
        os.makedirs(cls.repo)
        cls.git('init', '-q')
        # ---- v1
        cls.write('same.py', L('same', 20))
        cls.write('moved.py', L('moved', 30))
        cls.write('edited.py', L('edited', 20))
        cls.write('old/place.py', L('place', 25))
        cls.write('deleted.py', L('deleted', 10))
        cls.write('dup.py', ['alpha 1', 'alpha 2', 'alpha 3'] + L('dupfill', 5))
        cls.write('swap.py', ['block A', 'block B', 'block C'] + L('swapfill', 5))
        cls.write('tail.py', L('tail', 20))
        cls.commit('v1')
        # ---- v2
        cls.write('same.py', L('same', 20))  # untouched
        cls.write('moved.py', L('NEW top', 4) + L('moved', 30))  # a block moved down by four lines
        e = L('edited', 20); e[9] = 'edited line 10 CHANGED'
        cls.write('edited.py', e)  # one line edited
        os.makedirs(os.path.join(cls.repo, 'new'), exist_ok=True)
        cls.git('mv', 'old/place.py', 'new/place2.py')  # renamed, content the same
        cls.git('rm', '-q', 'deleted.py')  # deleted
        cls.write('dup.py', L('dupfill', 5) + ['alpha 1', 'alpha 2', 'alpha 3', 'gap', 'alpha 1', 'alpha 2', 'alpha 3'])  # the block now exists twice
        cls.write('swap.py', L('swapfill', 5) + ['block A', 'block B', 'block C'])  # the block moved below the rest, once
        t = L('tail', 20)
        cls.write('tail.py', t[:10] + ['inserted a', 'inserted b'] + t[10:])  # two lines inserted inside a range
        cls.commit('v2')

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    # ---- helpers
    @classmethod
    def git(cls, *args):
        return subprocess.run(['git', '-C', cls.repo, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', *args],
                              check=True, capture_output=True, text=True).stdout

    @classmethod
    def write(cls, path, lines):
        full = os.path.join(cls.repo, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'w') as f:
            f.write('\n'.join(lines) + '\n')

    @classmethod
    def commit(cls, tag):
        cls.git('add', '-A')
        cls.git('commit', '-q', '-m', tag)
        cls.git('tag', tag)

    def show(self, ref, path):
        return self.git('show', f'{ref}:{path}').split('\n')[:-1]

    def where(self, old_path, a, b, new_path=None):
        """Start line of the old lines a..b in the new file, found by searching the text (None when absent, 'many' when twice)."""
        old = self.show('v1', old_path)[a - 1:b]
        new = self.show('v2', new_path or old_path)
        hits = [i + 1 for i in range(len(new) - len(old) + 1) if new[i:i + len(old)] == old]
        return hits[0] if len(hits) == 1 else (None if not hits else 'many')

    PAGE = ('---\ntitle: T\nsubject: T\nlayer: concept\nfile: 11 T\nharness_tag: v1\n---\n'
            '## T: what it is\n\n{body}\n\n## T: common questions\n\nText with `code` and a | bar, no citation here.\n')

    def make_page(self, name, cites, tag='v1'):
        path = os.path.join(self.tmp, name)
        body = ' '.join('{src:' + c + '}' for c in cites)
        with open(path, 'w') as f:
            f.write(self.PAGE.replace('harness_tag: v1', f'harness_tag: {tag}').replace('{body}', body))
        return path

    def run_repin(self, pages, dry_run=False, **kw):
        report, stats, unmapped = repin.repin(self.repo, 'v1', 'v2', pages, dry_run, **kw)
        return report, stats, unmapped

    def cites(self, page):
        return re.findall(r'\{src:([^}]*)\}', rd(page))

    # ---- the cases
    def test_each_case(self):
        a, b = 10, 15
        moved_start = self.where('moved.py', a, b)
        place_start = self.where('old/place.py', 3, 8, 'new/place2.py')
        swap_start = self.where('swap.py', 1, 3)
        self.assertEqual(moved_start, a + 4)  # sanity of the helper: four lines were put on top
        before = ['same.py#L1-L5', 'moved.py#L10-L15', 'moved.py#L7', 'edited.py#L10', 'edited.py#L8-L12', 'edited.py#L1-L5',
                  'edited.py#L12-L15', 'old/place.py#L3-L8', 'old/place.py', 'deleted.py#L1-L3', 'deleted.py', 'dup.py#L1-L3',
                  'swap.py#L1-L3', 'tail.py#L8-L13', 'same.py#L99', 'same.py', 'moved.py#L10-L15', 'nothing.py#L1']
        page = self.make_page('p1.md', before)
        other = self.make_page('p2.md', ['moved.py#L10-L15'], tag='v0')
        other_text = rd(other)
        report, stats, unmapped = self.run_repin([page, other])
        after = self.cites(page)
        want = {
            'same.py#L1-L5': 'same.py#L1-L5',  # untouched file
            'moved.py#L10-L15': f'moved.py#L{moved_start}-L{moved_start + 5}',  # block moved by an insertion above it
            'moved.py#L7': f'moved.py#L{self.where("moved.py", 7, 7)}',  # a single line keeps the single-line form
            'edited.py#L10': 'edited.py#L10',  # the changed line itself: left as it is
            'edited.py#L8-L12': 'edited.py#L8-L12',  # edited inside, ends unchanged: left, listed
            'edited.py#L1-L5': 'edited.py#L1-L5',  # before the edit: unchanged
            'edited.py#L12-L15': 'edited.py#L12-L15',  # after a one-line edit, no shift: unchanged
            'old/place.py#L3-L8': f'new/place2.py#L{place_start}-L{place_start + 5}',  # rename followed
            'old/place.py': 'new/place2.py',  # path only, rename followed
            'deleted.py#L1-L3': 'deleted.py#L1-L3',
            'deleted.py': 'deleted.py',
            'dup.py#L1-L3': 'dup.py#L1-L3',  # old text occurs twice: not guessed
            'swap.py#L1-L3': f'swap.py#L{swap_start}-L{swap_start + 2}',  # moved block found by its old text, once
            'tail.py#L8-L13': 'tail.py#L8-L13',  # two lines inserted inside: not the same length
            'same.py#L99': 'same.py#L99',
            'same.py': 'same.py',
            'nothing.py#L1': 'nothing.py#L1',
        }
        self.assertEqual(len(after), len(before))
        for old, new in zip(before, after):
            self.assertEqual(new, want[old], f'{old}')
        # totals: run the same numbers from the outcome of each distinct citation
        self.assertEqual(stats['unchanged'] + stats['moved'] + stats['renamed'] + stats['unmapped'], len(before))
        self.assertEqual(stats['renamed'], 2)  # old/place.py with lines, and without
        self.assertEqual(stats['unmapped'], 8)  # edited x2, deleted x2, dup, tail, past the end, nothing.py
        self.assertEqual(stats['unchanged'], 4)  # same.py#L1-L5, edited.py#L1-L5, edited.py#L12-L15, same.py (path only)
        self.assertEqual(stats['moved'], 4)  # moved.py x3 and swap.py
        self.assertEqual(stats['found by old text'], 1)  # swap.py
        self.assertEqual(stats['path only'], 3)  # old/place.py, deleted.py, same.py
        # the report
        name = os.path.basename(page)
        self.assertIn(f'### {name}', report)
        self.assertNotIn('### p2.md', report)
        self.assertIn('`p2.md`: harness_tag is \'v0\', not \'v1\'', report)
        row = lambda c: next(l for l in report.split('\n') if l.startswith(f'| `{c}`'))
        self.assertIn('file deleted', row('deleted.py#L1-L3'))
        self.assertIn('file deleted', row('deleted.py'))
        self.assertIn('ambiguous: the old text occurs 2 times', row('dup.py#L1-L3'))
        self.assertIn('alpha 1', row('dup.py#L1-L3'))
        self.assertIn('lines changed |', row('edited.py#L10'))
        self.assertIn('edited line 10', self.show('v2', 'edited.py')[9])
        self.assertIn('edited line 10', row('edited.py#L10'))  # first line of the old text
        self.assertIn('lines changed inside the range, both ends unchanged', row('edited.py#L8-L12'))
        self.assertIn('lines changed inside the range, both ends unchanged', row('tail.py#L8-L13'))
        self.assertIn('past the end', row('same.py#L99'))
        self.assertIn('file did not exist at v1', row('nothing.py#L1'))
        self.assertIn('`old/place.py` to `new/place2.py`', report)
        self.assertIn('`deleted.py`', report)
        # a moved or renamed citation never appears among the unmapped
        for ok in ('moved.py#L10-L15', 'swap.py#L1-L3', 'old/place.py#L3-L8'):
            self.assertFalse(any(l.startswith(f'| `{ok}`') for l in report.split('\n')), ok)
        # pages: harness_tag set on the processed page only; nothing else but the citations changed
        text = rd(page)
        self.assertIn('harness_tag: v2\n', text)
        self.assertEqual(re.sub(r'\{src:[^}]*\}', '{src}', text.replace('harness_tag: v2', 'harness_tag: v1')),
                         re.sub(r'\{src:[^}]*\}', '{src}', self.PAGE.replace('{body}', ' '.join(['{src}'] * len(before)))))
        self.assertEqual(rd(other), other_text)

    def test_dry_run_changes_no_page(self):
        page = self.make_page('p3.md', ['moved.py#L10-L15'])
        original = rd(page)
        report, stats, _ = self.run_repin([page], dry_run=True)
        self.assertEqual(rd(page), original)
        self.assertEqual(stats['moved'], 1)
        self.assertIn('dry run', report)

    def test_accept_edited_inside(self):
        cites = ['edited.py#L8-L12', 'edited.py#L10', 'tail.py#L8-L13']
        _, stats, _ = self.run_repin([self.make_page('p4.md', cites)], dry_run=True)
        self.assertEqual((stats['unchanged'], stats['unmapped']), (0, 3))  # default: nothing edited inside is mapped
        _, stats, _ = self.run_repin([self.make_page('p5.md', cites)], dry_run=True, accept_inside=True)
        # edited.py#L8-L12: ends unchanged and same length: mapped. A changed single line, and a longer range, are still not.
        self.assertEqual((stats['unchanged'], stats['unmapped']), (1, 2))

    def test_malformed_and_duplicates(self):
        page = self.make_page('p6.md', ['same.py#L5-L2', 'same.py#Lx', 'moved.py#L10-L15', 'moved.py#L10-L15'])
        report, stats, unmapped = self.run_repin([page])
        self.assertEqual(stats['unmapped'], 2)
        self.assertEqual(stats['moved'], 2)
        self.assertEqual(self.cites(page), ['same.py#L5-L2', 'same.py#Lx'] + [f'moved.py#L{self.where("moved.py", 10, 15)}-L{self.where("moved.py", 10, 15) + 5}'] * 2)

    def test_cli_writes_report(self):
        page = self.make_page('p7.md', ['moved.py#L10-L15', 'deleted.py#L1'])
        report = os.path.join(self.tmp, 'sub', 'report.md')
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'repin.py'), '--from', 'v1', '--to', 'v2',
                            '--repo', self.repo, '--pages', page, '--report', report], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        text = rd(report)
        self.assertIn('# Repin report: v1 to v2', text)
        self.assertIn('| seen | 2 |', text)
        self.assertIn('| mapped, moved | 1', text)
        self.assertIn('file deleted', text)
        self.assertIn('harness_tag: v2', rd(page))

    def test_left_lists_what_is_still_in_the_pages(self):
        page = self.make_page('p8.md', ['deleted.py#L1-L3', 'edited.py#L10', 'moved.py#L10-L15'])
        report = os.path.join(self.tmp, 'left', 'report.md')
        tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'repin.py')
        r = subprocess.run([sys.executable, tool, '--from', 'v1', '--to', 'v2', '--repo', self.repo, '--pages', page, '--report', report],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        js = os.path.join(os.path.dirname(report), 'repin-unmapped.json')
        entries = json.loads(rd(js))
        self.assertEqual(sorted(e['citation'] for e in entries), ['deleted.py#L1-L3', 'edited.py#L10'])
        self.assertEqual({e['page'] for e in entries}, {'p8.md'})
        self.assertTrue(all(e['reason'] for e in entries))
        run = lambda: subprocess.run([sys.executable, tool, '--left', js, '--pages', page], capture_output=True, text=True)
        r = run()  # both still in the page: exit 1, counted per page
        self.assertEqual(r.returncode, 1)
        self.assertIn('p8.md: 2 left', r.stdout)
        self.assertIn('2 listed citations still in 1 pages', r.stdout)
        text = rd(page).replace('{src:deleted.py#L1-L3}', '{src:same.py#L1-L3}')  # a person fixes one of them
        with open(page, 'w') as f:
            f.write(text)
        r = run()
        self.assertEqual(r.returncode, 1)
        self.assertIn('p8.md: 1 left', r.stdout)
        self.assertIn('edited.py#L10', r.stdout)
        self.assertNotIn('deleted.py', r.stdout)
        text = rd(page).replace('{src:edited.py#L10}', '{src:edited.py#L9}')
        with open(page, 'w') as f:
            f.write(text)
        r = run()
        self.assertEqual(r.returncode, 0)
        self.assertIn('0 listed citations', r.stdout)


if __name__ == '__main__':
    unittest.main()
