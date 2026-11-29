"""Package the client-facing website only, without project notes or backups."""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, help='Use a separate path for a review archive.')
parser.add_argument('--cv', type=Path, help='Include a Word CV in a local review archive.')
args = parser.parse_args()
files = ['index.html', 'diagnostika-merani.html', 'packet-api.html',
         'output/pdf/jan-janda-profile-sk.pdf', 'output/pdf/jan-janda-profile-en.pdf',
         'output/cv/jan-janda-cv-en.docx']
out = root / 'output' / 'share'
target = args.output or out / 'jan-janda-portfolio-v1.0.zip'
if args.cv and not args.output:
    parser.error('--cv requires an explicit review archive path via --output')
target.parent.mkdir(parents=True, exist_ok=True)
manifest = {'version': target.stem if args.output else '1.0', 'files': []}
entries = {name: root / name for name in files}
if args.cv:
    entries['Jan-Janda-CV-EN.docx'] = args.cv
with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
    for name, path in entries.items():
        data = path.read_bytes()
        archive.writestr(name, data)
        manifest['files'].append({'path': name, 'sha256': hashlib.sha256(data).hexdigest()})
    archive.writestr('START-HERE.txt',
        'Ján Janda | Software, AI & web solutions\n\n'
        'EN: Extract this archive and open index.html in your browser. Use EN in the top navigation for English. '
        'The PDFs are in output/pdf and the English Word CV is in output/cv. The diagnostic demo uses synthetic data. '
        'PDF links point to the public domain and open the new material after publication.\n'
        + ('The English Word CV is included as Jan-Janda-CV-EN.docx.\n' if args.cv else '') +
        '\n'
        'SK: Rozbaľte archív a otvorte index.html v prehliadači. Jazyk môžete prepnúť v hornej navigácii. '
        'PDF profily sú v output/pdf a anglické Word CV je v output/cv. Ukážka diagnostiky používa syntetické dáta. '
        'Odkazy z PDF smerujú na verejnú doménu a nový obsah otvoria po zverejnení.\n'
        + ('Anglické CV vo Worde je súbor Jan-Janda-CV-EN.docx.\n' if args.cv else ''))
    archive.writestr('MANIFEST.json', json.dumps(manifest, ensure_ascii=False, indent=2))
with zipfile.ZipFile(target) as archive:
    assert archive.testzip() is None
    for item in manifest['files']:
        assert hashlib.sha256(archive.read(item['path'])).hexdigest() == item['sha256']
print(target)
