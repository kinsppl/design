"""Brings the newest design system here, so this site is never behind.
  python3 tools/sync.py <folder of kinsppl/design-system>
Copies every part unchanged and adds the site's own tabs to index.html. Never edit the copied files here: change kinsppl/design-system first."""
import os, re, shutil, subprocess, sys
D = os.path.abspath(sys.argv[1]); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
rev = subprocess.run(['git', '-C', D, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
for f in ('css', 'js', 'assets', 'dist', 'old'): shutil.copytree(f'{D}/{f}', f, dirs_exist_ok=True)   # this site's own files (assets/brand, css/footer.css) stay
for f in ('parts.json', 'AGENTS.md', 'tools/check.py', 'tools/export.py'): shutil.copy(f'{D}/{f}', f)
NAV = '<nav class="tabs sitenav" aria-label="JY Not design"><a href="./" aria-current=page>Design system</a><a href="laws/">UX laws</a></nav>\n'
s = open(f'{D}/index.html').read(); assert '<body><main>\n' in s
s = s.replace('<body><main>\n', '<body><main>\n' + NAV, 1).replace('</style>', '.sitenav{margin:16px 16px 0}\n</style>', 1); open('index.html', 'w').write(s)
r = open('README.md').read(); r = re.sub(r'design-system at \w+', f'design-system at {rev}', r); open('README.md', 'w').write(r); print('design system copied from', rev)
