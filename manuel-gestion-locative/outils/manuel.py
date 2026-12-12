#!/usr/bin/env python3
"""Assemble le manuel complet (PDF) : ouverture + fiches 01 à 09 + annexes + index, avec pagination continue et signets.
Lancer : python3 outils/manuel.py"""
import json, re, subprocess, io, os, unicodedata
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L = os.path.join(B, 'livrables'); O = os.path.join(B, 'outils')
PARTS = [('Fiche 01 – Maîtriser La Solution Crypto', 'Fiche-01_Maitriser-La-Solution-Crypto', 'Interface, modules, procédures vérifiées dans l’aide officielle, captures annotées.', '01'),
 ('Fiche 02 – Les différents types de baux', 'Fiche-02_Les-differents-types-de-baux', 'Baux d’habitation, commerciaux, professionnels ; tableau comparatif.', '02'),
 ('Fiche 03 – Les réglementations du métier', 'Fiche-03_Les-reglementations-du-metier', 'Loi Hoguet, loi de 1989, charges, honoraires, délais légaux, vos quatre communes.', '03'),
 ('Fiche 04 – La restitution du dépôt de garantie', 'Fiche-04_La-restitution-du-depot-de-garantie', 'Délais, 38 situations de retenue, vétusté, procédure en 19 étapes.', '04'),
 ('Fiche 05 – La facturation des honoraires', 'Fiche-05_La-facturation-des-honoraires', 'Quinze types d’honoraires, plafonds, TVA, facture et avoir.', '05'),
 ('Fiche 06 – Tous les calculs', 'Fiche-06_Tous-les-calculs', 'Charges, révision, proratas, dépôt, honoraires, reversement ; formules Excel.', '06'),
 ('Fiche 07 – Les procédures comptables', 'Fiche-07_Les-procedures-comptables', 'Débit, crédit, opérations quotidiennes à annuelles, corrections, planning, checklists.', '07'),
 ('Fiche 08 – La gestion des impayés locatifs', 'Fiche-08_La-gestion-des-impayes-locatifs', 'Phase amiable, garanties, contentieux, neuf modèles de courriers.', '08'),
 ('Fiche 09 – Le lexique professionnel', 'Fiche-09_Le-lexique-professionnel', 'Les termes et sigles du métier en sept rubriques.', '09'),
 ('Annexes – Mémos et outils pratiques', 'Annexes_Memos-et-outils-pratiques', 'Formulaire, délais, charges, retenues, honoraires, calendrier, modèles, checklists, arbres de décision.', 'An.')]
rd = lambda n: PdfReader(os.path.join(L, n + '.pdf'))
norm = lambda s: unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().replace('’', "'")
docs = [(t, rd(f), r, k) for t, f, r, k in PARTS]
texts = [[norm(x) for x in subprocess.check_output(['pdftotext', '-layout', os.path.join(L, f + '.pdf'), '-']).decode().split('\f')[:len(rd(f).pages)]] for _, f, _, _ in PARTS]
termes = json.loads(subprocess.check_output(['node', '-e', "const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');const T=new Function('require',s.slice(0,s.indexOf('const fiche = t =>'))+';return T')(require);console.log(JSON.stringify(T.map(t=>t[0])))", os.path.join(O, 'fiche09.js')], cwd=O))
def data(n_ouv, n_idx):
    starts, cur = [], n_ouv + 1
    for _, d, _, _ in docs: starts.append(cur); cur += len(d.pages)
    total = cur - 1 + n_idx
    parties = [{'titre': t, 'resume': r, 'debut': s} for (t, _, r, _), s in zip(docs, starts)] + [{'titre': 'Index alphabétique', 'resume': 'Les termes du lexique et les fiches où ils sont traités.', 'debut': cur}]
    idx = []
    for t in termes:
        n = norm(t); pat = re.compile(r'(?<![a-z])' + re.escape(n) + r'(?![a-z])')
        lex = next((starts[8] + i for i, tx in enumerate(texts[8]) if i >= 5 and re.search(r'(^|\n)\s*' + re.escape(n) + r'\s{2,}\S.*famille :', tx)), None)
        fi = [k for (_, _, _, k), tx in zip(docs, texts) if k != '09' and sum(len(pat.findall(x)) for x in tx) >= 3]
        idx.append([t, lex, ' · '.join(fi)])
    json.dump({'parties': parties, 'total': total, 'index': idx}, open(os.path.join(O, 'manuel_data.json'), 'w'), ensure_ascii=False)
    return starts, total
def gen(q): subprocess.check_call(['node', os.path.join(O, 'manuel.js'), q], cwd=B, stdout=subprocess.DEVNULL)
n_ouv, n_idx = 6, 5
for _ in range(3):
    starts, total = data(n_ouv, n_idx); gen('ouverture'); gen('index')
    a, b = len(rd('Manuel_Ouverture').pages), len(rd('Manuel_Index').pages)
    if (a, b) == (n_ouv, n_idx): break
    n_ouv, n_idx = a, b
w = PdfWriter(); seq = [('Ouverture et sommaire général', rd('Manuel_Ouverture'))] + [(t, d) for t, d, _, _ in docs] + [('Index alphabétique', rd('Manuel_Index'))]
pdfmetrics.registerFont(TTFont('Carlito', '/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf'))
n = 0
for titre, d in seq:
    w.add_outline_item(titre, n)
    for pg in d.pages:
        n += 1
        if n > 1:
            buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(float(pg.mediabox.width), float(pg.mediabox.height)))
            c.setFont('Carlito', 8); c.setFillGray(0.35); c.drawCentredString(float(pg.mediabox.width) / 2, 16, f'Manuel complet – page {n} / {total}'); c.save(); buf.seek(0)
            pg.merge_page(PdfReader(buf).pages[0])
        w.add_page(pg)
assert n == total, (n, total)
w.add_metadata({'/Title': 'Guide pratique professionnel – Comptabilité en gestion locative', '/Subject': 'Formation professionnelle – La Solution Crypto (Immobilier)'})
out = os.path.join(L, 'MANUEL-COMPLET_Comptabilite-en-gestion-locative.pdf'); w.write(out)
for f in ('Manuel_Ouverture', 'Manuel_Index'):
    for e in ('.pdf', '.docx'):
        try: os.remove(os.path.join(L, f + e))
        except OSError: pass
print(out, total, 'pages ; ouverture', n_ouv, '; index', n_idx, '; débuts', starts)
