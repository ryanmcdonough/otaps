"""Generate the OTAPS Claude plugin references and a local ZIP from the repository."""
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'integrations/claude'
REF = PLUGIN / 'skills/review/references'


def build():
    REF.mkdir(parents=True, exist_ok=True)
    (PLUGIN/'tools').mkdir(exist_ok=True)
    (PLUGIN/'tools/history.py').write_bytes((ROOT/'scripts/history.py').read_bytes())
    for name, origin in {
        'history.md':'HISTORY.md', 'history-template.md':'templates/history.md',
        'collecting.md':'COLLECTING.md','history-example.md':'reviews/history-example.md',
        'history-example.json':'reviews/history-example.json',
        'profiles.md':'profiles/README.md', 'guide.md':'GUIDE.md', 'framework.md':'FRAMEWORK.md',
        'project-review.md':'templates/project-review.md', 'decision-trace.md':'templates/decision-trace.md',
        'cases.yaml':'assurance-suite/cases/cases.yaml', 'fixture.yaml':'assurance-suite/fixtures/firm.yaml',
        'review.schema.json':'schemas/review.schema.json', 'manual.schema.json':'schemas/manual.schema.json'
    }.items():
        source = (ROOT / origin).read_text(encoding='utf-8')
        if name.endswith('.md'):
            source = re.sub(r'\[([^]]+)\]\(([^)]+)\)', r'\1', source)
        (REF / name).write_bytes(source.encode('utf-8'))
    manifest = json.loads((PLUGIN / '.claude-plugin/plugin.json').read_text())
    version = manifest['version'].rsplit('.', 1)[0] if manifest['version'].endswith('.0') else manifest['version']
    path = ROOT/'dist'/f'OTAPS-Claude-Review-Plugin-v{version}.zip'
    path.parent.mkdir(exist_ok=True)
    with ZipFile(path,'w',compression=ZIP_DEFLATED) as archive:
        for folder in ['.claude-plugin', 'agents', 'skills', 'tools', 'LICENSES']:
            for file in sorted((PLUGIN / folder).rglob('*')):
                if file.is_file() and file.suffix in {'.json','.md','.txt','.yaml','.py'}:
                    archive.write(file, Path('otaps')/file.relative_to(PLUGIN))
        for name in ['README.md','LICENSE.md']:
            archive.write(PLUGIN/name,Path('otaps')/name)
    print(path)


if __name__ == '__main__':
    build()
