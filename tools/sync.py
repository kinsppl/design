"""Brings the newest design system here, so this site is never behind.
  python3 tools/sync.py <folder of kinsppl/design-system>
Copies every part unchanged and adds the site's own tabs to index.html. Never edit the copied files here: change kinsppl/design-system first."""
import os, re, shutil, subprocess, sys
D = os.path.abspath(sys.argv[1]); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
rev = subprocess.run(['git', '-C', D, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
for f in ('css', 'js', 'assets', 'dist', 'old', 'rules'): shutil.copytree(f'{D}/{f}', f, dirs_exist_ok=True)   # this site's own files (assets/brand, css/footer.css) stay
for f in ('parts.json', 'rules.json', 'AGENTS.md', 'tools/rules.py', 'tools/tiles.py', 'tools/check.py', 'tools/export.py'): shutil.copy(f'{D}/{f}', f)
for f, up in (('index.html', ''), ('rules/index.html', '../')):   # this site has one more tab: UX laws
    s = open(f'{D}/{f}').read(); assert s.index('sitenav" aria-label') < s.index('</nav>'); open(f, 'w').write(s.replace('</nav>', f'<a href="{up}laws/">UX laws</a></nav>', 1))
r = open('README.md').read(); r = re.sub(r'design-system at \w+', f'design-system at {rev}', r); open('README.md', 'w').write(r); print('design system copied from', rev)
