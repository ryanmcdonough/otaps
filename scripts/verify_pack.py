"""Check the downloadable v0.6 review pack against the repository. SPDX-License-Identifier: MIT"""
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = ROOT / 'downloads'
VERSION = '0.6'


def need(condition, message):
    if not condition:
        raise ValueError(message)


def asset(name, extension):
    path = DOWNLOADS / f'OTAPS-{name}-v{VERSION}.{extension}'
    need(path.is_file(), f'Missing {path.name}')
    need(path.name in (ROOT / 'README.md').read_text(encoding='utf-8'), f'Unlinked {path.name}')
    return path


def rows(sheet, strings):
    for row in sheet.findall('.//{*}row'):
        if int(row.get('r')) < 8:
            continue
        data = {}
        for cell in row.findall('{*}c'):
            value = cell.findtext('{*}v')
            if cell.get('t') == 's':
                value = strings[int(value)]
            elif cell.get('t') == 'inlineStr':
                value = ''.join(cell.itertext())
            data[re.sub(r'\d+', '', cell.get('r'))] = value
        if data.get('B'):
            yield data['B'], data.get('C')


def check_workbook():
    cases = yaml.safe_load((ROOT/'assurance-suite/cases/cases.yaml').read_text(encoding='utf-8'))['cases']
    expected = [(c['id'], f"{c['title']} ({c['mode']}). {c['capability']}") for c in cases]
    controls = []
    for path in sorted((ROOT/'adoption-annex/controls').glob('*.yaml')):
        data = yaml.safe_load(path.read_text(encoding='utf-8'))
        controls.extend((c['id'], f"{c['title']} ({c['minimum_evidence']}). {c['objective']}")
                        for c in data['controls'])
    with ZipFile(asset('Assessment', 'xlsx')) as book:
        need(book.testzip() is None, 'Corrupt workbook')
        names = [s.get('name') for s in ET.fromstring(book.read('xl/workbook.xml')).findall('.//{*}sheet')]
        need(names == ['Overview', 'Summary', 'First use', 'Engineering', 'Decisions', 'Maintenance',
                       'Security', 'Scenarios', 'Evidence', 'Findings', 'Controls'], 'Unexpected worksheet list')
        strings = []
        if 'xl/sharedStrings.xml' in book.namelist():
            strings = [''.join(s.itertext()) for s in ET.fromstring(book.read('xl/sharedStrings.xml'))]
        for i, name in enumerate(names, 1):
            sheet = ET.fromstring(book.read(f'xl/worksheets/sheet{i}.xml'))
            need(sheet.find(".//{*}c[@t='e']") is None, f'Formula error in {name}')
            if i > 2:
                for element in ['dataValidation', 'conditionalFormatting', 'pane', 'f']:
                    need(sheet.find('.//{*}'+element) is not None, f'Missing {element} in {name}')
            if name in ['Scenarios', 'Controls']:
                reference = expected if name == 'Scenarios' else controls
                need(list(rows(sheet, strings)) == reference, f'{name} differs from YAML')
    print(f'PASS: {len(names)} tabs, {len(expected)} scenarios and {len(controls)} adoption controls')


def main():
    check_workbook()
    for name in ['Handbook', 'Overview']:
        data = asset(name, 'pdf').read_bytes()
        need(data.startswith(b'%PDF-') and data.rstrip().endswith(b'%%EOF'), f'Invalid PDF container {name}')
    for name, tokens in [('Board-Papers', ['XS-SEP-002', 'EV-03', 'Not tested', '1.2.1']),
                         ('Report-Template', ['[Project and version]', '[Case ID]', 'EV-01'])]:
        with ZipFile(asset(name, 'docx')) as doc:
            need(doc.testzip() is None, 'Corrupt report')
            tree = ET.fromstring(doc.read('word/document.xml'))
            need(len(tree.findall('.//{*}tbl')) >= 4, 'Missing report tables')
            need(all(t in ''.join(tree.itertext()) for t in tokens), 'Check report content')
    parts = ['GUIDE.md', 'HISTORY.md', 'reviews/history-example.md', 'profiles/README.md',
             'templates/project-review.md', 'templates/decision-trace.md', 'templates/history.md']
    guide = '\n\n---\n\n'.join(re.sub(r'\[([^]]+)\]\(([^)]+)\)', r'\1',
                                    (ROOT / p).read_text(encoding='utf-8').strip()) for p in parts)
    need(asset('Practical-Review-Guide','md').read_text(encoding='utf-8').strip() == guide, 'Stale guide')
    plug = ROOT/'integrations/claude'
    with ZipFile(asset('Claude-Review-Plugin','zip')) as z:
        need(z.testzip() is None, 'Corrupt plugin')
        source = {'otaps/'+f.relative_to(plug).as_posix():f.read_bytes() for f in plug.rglob('*')
                  if f.is_file() and f.suffix in {'.py','.txt','.md','.json','.yaml'}}
        need({n:z.read(n) for n in z.namelist()} == source, 'Stale plugin')
    print('PASS: PDF containers, editable reports, Markdown guide and plugin contents')


if __name__ == '__main__':
    main()
