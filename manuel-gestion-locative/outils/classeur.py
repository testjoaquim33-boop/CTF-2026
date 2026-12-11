# Classeur Excel – Calculs de gestion locative (16 onglets). Lancer : python3 outils/classeur.py
import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L

NAVY, BLUE, LIGHT, GREY = '1B2A56', '2E6DB4', 'DCEBFA', 'F2F4F7'
IN, OKBG, NOBG, WABG = 'FFF6CC', 'E4F4EA', 'FBE7E5', 'FDEFD9'
thin = Side(style='thin', color='C9D1DC'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
EUR, PCT, DATE, IDX, INT = '#,##0.00 €', '0.00 %', 'DD/MM/YYYY', '0.00', '0'
wb = Workbook(); wb.remove(wb.active)
RECAP = []  # (onglet, calcul, formule en clair, formule Excel FR)


def sheet(name, title, sub, widths=(46, 20, 58)):
    ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False; ws.ncols = len(widths)
    for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(widths))
    c = ws['A1']; c.value = title; c.font = Font(bold=True, size=14, color='FFFFFF'); c.fill = PatternFill('solid', fgColor=NAVY); c.alignment = Alignment(vertical='center'); ws.row_dimensions[1].height = 26
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(widths))
    c = ws['A2']; c.value = sub; c.font = Font(italic=True, size=10, color='44505F'); c.alignment = Alignment(wrap_text=True, vertical='top'); ws.row_dimensions[2].height = 44
    ws.merge_cells(start_row=3, start_column=1, end_row=3, end_column=len(widths))
    c = ws['A3']; c.value = 'Cellules JAUNES « ✎ » = à saisir · cellules GRISES « ■ » = calculées, ne pas modifier · Exemple pédagogique – données fictives · Outil d’aide au calcul, pas une validation juridique.'
    c.font = Font(size=9, bold=True, color=BLUE); c.alignment = Alignment(wrap_text=True); ws.row_dimensions[3].height = 26
    ws.freeze_panes = 'A4'; ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.oddFooter.center.text = 'Guide pratique – Comptabilité en gestion locative · &A · page &P/&N'
    return ws


def style(c, kind, fmt=None):
    c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical='center')
    if fmt: c.number_format = fmt
    if kind == 'in': c.fill = PatternFill('solid', fgColor=IN); c.font = Font(color='1F3A8A', bold=True)
    elif kind == 'out': c.fill = PatternFill('solid', fgColor=GREY); c.font = Font(bold=True)
    elif kind == 'head': c.fill = PatternFill('solid', fgColor=NAVY); c.font = Font(bold=True, color='FFFFFF')
    elif kind == 'msg': c.fill = PatternFill('solid', fgColor=LIGHT); c.font = Font(bold=True, color=NAVY)
    elif kind == 'sec': c.font = Font(bold=True, size=12, color=NAVY)


def block(ws, r, items, K=None):
    """items : (clé, libellé, valeur|formule, type 'in'|'out'|'msg'|'sec', format, commentaire). Les formules utilisent {clé}."""
    K = K if K is not None else {}
    for it in items:
        key, lab, val, kind, fmt, com = (list(it) + [None] * 6)[:6]
        if kind == 'sec':
            c = ws.cell(r, 1, lab); style(c, 'sec'); c.border = Border(bottom=Side(style='medium', color=BLUE)); r += 1; continue
        a = ws.cell(r, 1, ('✎ ' if kind == 'in' else '■ ' if kind == 'out' else '➜ ') + lab); a.border = BOX; a.alignment = Alignment(wrap_text=True, vertical='center')
        b = ws.cell(r, 2); K[key] = f'$B${r}'
        b.value = val.format(**K) if isinstance(val, str) and val.startswith('=') else val
        style(b, kind, fmt)
        c = ws.cell(r, 3, com); c.font = Font(size=9, italic=True, color='44505F'); c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = BOX
        n = getattr(ws, 'ncols', 3)
        if kind == 'msg': ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=n); ws.row_dimensions[r].height = 30
        elif n > 3 and com: ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=n)
        r += 1
    return r + 1, K


def dv_list(ws, cell, values):
    d = DataValidation(type='list', formula1='"' + ','.join(values) + '"', allow_blank=False, showErrorMessage=True, errorTitle='Valeur non prévue', error='Choisir une valeur dans la liste.'); ws.add_data_validation(d); d.add(cell)


def dv_num(ws, cell, lo=0):
    d = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1=str(lo), showErrorMessage=True, errorTitle='Saisie incorrecte', error='Saisir un nombre positif.'); ws.add_data_validation(d); d.add(cell)


def alert(ws, rng, test, color):
    ws.conditional_formatting.add(rng, FormulaRule(formula=[test], fill=PatternFill('solid', bgColor=color, fgColor=color), font=Font(bold=True)))


def heads(ws, r, labels):
    for i, t in enumerate(labels, 1): style(ws.cell(r, i, t), 'head')
    ws.row_dimensions[r].height = 30


D = dt.date
# ───────────────────────── 1. Mode d'emploi
ws = sheet('Mode d\'emploi', 'Classeur de calculs – Comptabilité en gestion locative', 'Accompagne la fiche 06 « Tous les calculs ». Chaque onglet reprend un calcul du manuel avec un exemple fictif déjà saisi : remplacez les cellules jaunes par vos données.', (30, 100))
rows = [('Règles d’utilisation', None), ('1. Saisir', 'Uniquement dans les cellules jaunes marquées « ✎ ». Les listes déroulantes limitent les choix possibles.'),
        ('2. Lire', 'Les cellules grises marquées « ■ » sont calculées. Les lignes bleues « ➜ » affichent un message de contrôle ou une alerte.'),
        ('3. Vérifier', 'Refaire le calcul à la main sur un dossier (fiche 06) avant de se fier à un onglet. Comparer avec le résultat de La Solution Crypto.'),
        ('4. Paramètres légaux', 'Plafonds, délais et taux figurent dans des cellules jaunes « Paramètre » avec leur source. Ils ont été vérifiés le 11 décembre 2026 sur Service-Public et l’INSEE (fiche 03) : les revérifier avant usage.'),
        ('5. Indices', 'Les indices IRL, ILC, ILAT et ICC ne sont pas stockés : saisir les valeurs publiées par l’INSEE (insee.fr) pour le trimestre de référence du bail.'),
        ('6. Limites', 'Ce classeur est un outil d’aide au calcul et de contrôle. Il ne constitue ni une validation juridique ni une validation comptable. Le bail, le mandat et les procédures de l’agence priment. En cas de doute : responsable comptable.'),
        ('7. Confidentialité', 'Les exemples sont fictifs. Ne pas enregistrer de données réelles de clients dans un fichier sorti de l’agence.'),
        ('Onglets', None)]
tabs = [('Régul charges', 'Régularisation annuelle des charges locatives d’un lot'), ('Révision IRL', 'Révision annuelle d’un loyer d’habitation'), ('Révision ILC-ILAT', 'Indexation d’un loyer commercial ou professionnel'),
        ('Prorata loyer', 'Loyer d’un mois incomplet (entrée, sortie)'), ('Prorata charges', 'Charges ou provisions sur une période incomplète'), ('TEOM', 'Part de taxe d’enlèvement des ordures ménagères à récupérer'),
        ('Restitution DG', 'Décompte de sortie, date limite, majoration de retard'), ('Vétusté', 'Part restant à la charge du locataire après abattement'), ('Honoraires', 'Honoraires de gestion et de location'),
        ('HT-TVA-TTC', 'Conversions dans les trois sens'), ('Reversement propriétaire', 'Montant à reverser au mandant'), ('Échéancier', 'Plan d’apurement d’une dette'),
        ('Suivi impayés', 'Tableau de suivi et ancienneté des retards'), ('Contrôle rapprochement', 'Rapprochement bancaire et contrôle des fonds mandants'), ('Récap formules', 'Toutes les formules, en clair et en Excel français')]
r = 5
for a, b in rows:
    c = ws.cell(r, 1, a)
    if b is None: style(c, 'sec'); r += 1; continue
    c.font = Font(bold=True); c.border = BOX; c.alignment = Alignment(vertical='top'); d = ws.cell(r, 2, b); d.alignment = Alignment(wrap_text=True, vertical='top'); d.border = BOX; ws.row_dimensions[r].height = 32; r += 1
for a, b in tabs:
    c = ws.cell(r, 1, a); c.hyperlink = f"#'{a}'!A1"; c.font = Font(color=BLUE, underline='single', bold=True); c.border = BOX; d = ws.cell(r, 2, b); d.border = BOX; r += 1
r += 1; ws.cell(r, 1, 'Mise à jour').font = Font(bold=True); ws.cell(r, 2, '11 décembre 2026 – version 2')

# ───────────────────────── 2. Régul charges
ws = sheet('Régul charges', 'Régularisation annuelle des charges locatives', 'Solde = quote-part de charges récupérables du lot sur la période d’occupation − provisions appelées. Positif : complément dû par le locataire. Négatif : trop-perçu à rembourser.', (40, 16, 16, 16, 16, 18, 40))
r, K = block(ws, 5, [(None, 'Période', None, 'sec'),
    ('deb', 'Début de l’exercice de charges', D(2025, 1, 1), 'in', DATE, 'Exercice du décompte (souvent l’année civile ou l’exercice du syndic)'),
    ('fin', 'Fin de l’exercice de charges', D(2025, 12, 31), 'in', DATE),
    ('ent', 'Début d’occupation du locataire', D(2025, 4, 1), 'in', DATE, 'Laisser le début d’exercice si le locataire était déjà présent'),
    ('sor', 'Fin d’occupation du locataire', D(2025, 12, 31), 'in', DATE, 'Laisser la fin d’exercice si le locataire est toujours présent'),
    ('jex', 'Jours de l’exercice', '={fin}-{deb}+1', 'out', INT), ('joc', 'Jours d’occupation dans l’exercice', '=MAX(0,MIN({fin},{sor})-MAX({deb},{ent})+1)', 'out', INT),
    ('pro', 'Coefficient de prorata', '=IF({jex}>0,{joc}/{jex},0)', 'out', '0.0000', 'Jours d’occupation ÷ jours de l’exercice')])
ws.cell(r, 1, 'Charges récupérables de l’exercice').font = Font(bold=True, size=12, color=NAVY); r += 1
heads(ws, r, ['Poste (décret n° 87-713)', '✎ Montant récupérable immeuble', '✎ Tantièmes du lot', '✎ Total tantièmes', '■ Quote-part annuelle du lot', '■ Part du locataire (prorata)', 'Commentaire']); r += 1
posts = [('Eau froide / eau chaude (relevés)', 4200, 62, 1000), ('Chauffage collectif', 9800, 58, 1000), ('Entretien des parties communes', 6400, 45, 1000), ('Ascenseur (part récupérable)', 2100, 45, 1000),
         ('Espaces verts', 900, 45, 1000), ('Taxe d’enlèvement des ordures ménagères', 0, 0, 1), ('Autre poste récupérable', 0, 0, 1), ('Autre poste récupérable', 0, 0, 1)]
f0 = r
for nm, m, t, tt in posts:
    ws.cell(r, 1, nm).border = BOX
    for i, v in ((2, m), (3, t), (4, tt)): c = ws.cell(r, i, v); style(c, 'in', EUR if i == 2 else INT); dv_num(ws, c.coordinate)
    c = ws.cell(r, 5, f'=IF(D{r}>0,ROUND(B{r}*C{r}/D{r},2),0)'); style(c, 'out', EUR)
    c = ws.cell(r, 6, f'=ROUND(E{r}*{K["pro"]},2)'); style(c, 'out', EUR); ws.cell(r, 7).border = BOX; r += 1
ws.cell(f0 + 5, 7, 'La TEOM se calcule dans l’onglet « TEOM » : reporter ici 0 ou saisir le résultat avec tantièmes 1/1.').font = Font(size=9, italic=True)
ws.cell(r, 1, 'Total').font = Font(bold=True)
for i in (2, 5, 6): c = ws.cell(r, i, f'=SUM({L(i)}{f0}:{L(i)}{r-1})'); style(c, 'out', EUR)
K['tot'] = f'$F${r}'; r += 2
r, K = block(ws, r, [(None, 'Solde', None, 'sec'), ('prm', 'Provision mensuelle appelée', 115.00, 'in', EUR), ('nbm', 'Nombre de mois appelés sur la période', 9, 'in', INT, 'Ou saisir directement le total ci-dessous'),
    ('prv', 'Total des provisions appelées', '=ROUND({prm}*{nbm},2)', 'out', EUR), ('sol', 'Solde de régularisation', '=ROUND({tot}-{prv},2)', 'out', EUR, 'Positif = dû par le locataire ; négatif = à lui rembourser'),
    ('msg', 'Lecture du résultat', '=IF({sol}>0,"Complément à quittancer au locataire : "&FIXED({sol},2)&" €",IF({sol}<0,"Trop-perçu à rembourser au locataire : "&FIXED(-{sol},2)&" €","Compte soldé"))', 'msg'),
    ('new', 'Nouvelle provision mensuelle indicative', '=IF({joc}>0,ROUND({tot}/{joc}*{jex}/12,2),0)', 'out', EUR, 'Charges de l’exercice ramenées à l’année ÷ 12. À ajuster selon le budget prévisionnel.'),
    ('al', 'Alerte', '=IF({joc}=0,"⚠ Aucune occupation sur l’exercice : vérifier les dates",IF({sol}>{prv}*0.5,"⚠ Complément supérieur à 50 % des provisions : vérifier les postes et proposer un étalement","✔ Pas d’anomalie détectée"))', 'msg')], K)
RECAP += [('Régul charges', 'Quote-part du lot', 'Charge récupérable × tantièmes du lot ÷ total des tantièmes', '=ARRONDI(B14*C14/D14;2)'), ('Régul charges', 'Prorata d’occupation', 'Jours d’occupation ÷ jours de l’exercice', '=MAX(0;MIN(fin;sortie)-MAX(début;entrée)+1)/(fin-début+1)'),
          ('Régul charges', 'Solde', 'Part du locataire − provisions appelées', '=ARRONDI(total-provisions;2)')]

# ───────────────────────── 3. Révision IRL
ws = sheet('Révision IRL', 'Révision annuelle du loyer d’habitation (IRL)', 'Nouveau loyer = loyer en cours × nouvel indice ÷ indice précédent, même trimestre de référence. La révision n’est possible que si le bail la prévoit.')
r, K = block(ws, 5, [(None, 'Données du bail', None, 'sec'), ('loy', 'Loyer mensuel hors charges en cours', 650.00, 'in', EUR), ('tri', 'Trimestre de référence du bail', 'T3', 'in', None, 'Celui indiqué au bail'),
    ('old', 'Indice précédent (même trimestre, année N-1)', 145.77, 'in', IDX, 'IRL du 3e trimestre 2025 (INSEE)'), ('new', 'Nouvel indice (même trimestre, année N)', 148.06, 'in', IDX, 'IRL du 3e trimestre 2026, paru le 15/10/2026 (INSEE)'),
    ('dpr', 'Date de révision prévue au bail', D(2026, 12, 1), 'in', DATE), ('dde', 'Date à laquelle la révision est demandée', D(2026, 12, 1), 'in', DATE, 'Date d’envoi de l’avis au locataire'),
    ('dpe', 'Classe énergétique du logement (DPE)', 'D', 'in', None, 'Liste : A à G, ou « Absent »'), ('cla', 'Le bail contient une clause de révision', 'Oui', 'in'),
    (None, 'Résultat', None, 'sec'), ('nl', 'Nouveau loyer mensuel', '=ROUND({loy}*{new}/{old},2)', 'out', EUR), ('aug', 'Augmentation mensuelle', '=ROUND({nl}-{loy},2)', 'out', EUR), ('var', 'Variation de l’indice', '={new}/{old}-1', 'out', PCT),
    ('eff', 'Date d’effet à retenir', '=MAX({dpr},{dde})', 'out', DATE, 'La révision demandée en retard ne prend effet qu’à la date de la demande'),
    ('a1', 'Contrôle clause', '=IF({cla}="Oui","✔ Révision prévue au bail","✘ Pas de clause : aucune révision possible")', 'msg'),
    ('a2', 'Contrôle DPE', '=IF(OR({dpe}="F",{dpe}="G"),"✘ Logement classé F ou G : révision à la hausse interdite (voir fiche 03)",IF({dpe}="Absent","⚠ DPE absent : à faire vérifier avant révision","✔ Classe énergétique compatible"))', 'msg'),
    ('a3', 'Contrôle délai', '=IF({dde}>EDATE({dpr},12),"✘ Demande plus d’un an après la date prévue : révision de cette année perdue",IF({dde}>{dpr},"⚠ Demande tardive : effet à la date de la demande, sans rattrapage","✔ Demande dans les temps"))', 'msg'),
    ('a4', 'Contrôle indice', '=IF({new}<{old},"⚠ Indice en baisse : vérifier la clause (révision à la hausse uniquement ?)","✔ Indice en hausse")', 'msg')])
dv_list(ws, K['tri'], ['T1', 'T2', 'T3', 'T4']); dv_list(ws, K['dpe'], list('ABCDEFG') + ['Absent']); dv_list(ws, K['cla'], ['Oui', 'Non'])
for k in ('a1', 'a2', 'a3', 'a4'): alert(ws, K[k], f'LEFT({K[k]},1)="✘"', NOBG); alert(ws, K[k], f'LEFT({K[k]},1)="⚠"', WABG); alert(ws, K[k], f'LEFT({K[k]},1)="✔"', OKBG)
RECAP += [('Révision IRL', 'Nouveau loyer', 'Loyer × nouvel indice ÷ indice précédent', '=ARRONDI(B6*B9/B8;2)'), ('Révision IRL', 'Variation', 'Nouvel indice ÷ indice précédent − 1', '=B9/B8-1')]

# ───────────────────────── 4. Révision ILC-ILAT
ws = sheet('Révision ILC-ILAT', 'Indexation d’un loyer commercial ou professionnel (ILC, ILAT, ICC)', 'Même principe que l’IRL, avec l’indice et la périodicité prévus au bail. L’alerte de variation compare le nouveau loyer au loyer d’origine.')
r, K = block(ws, 5, [(None, 'Données du bail', None, 'sec'), ('ind', 'Indice prévu au bail', 'ILC', 'in', None, 'ILC, ILAT ou ICC selon le bail'), ('loy', 'Loyer annuel hors taxes en cours', 24000.00, 'in', EUR),
    ('ori', 'Loyer annuel fixé à l’origine ou à la dernière fixation', 22800.00, 'in', EUR, 'Fixation contractuelle ou judiciaire précédente'),
    ('old', 'Indice de base (dernière indexation)', 136.81, 'in', IDX, 'ILC du 2e trimestre 2025 (INSEE)'), ('new', 'Nouvel indice', 137.16, 'in', IDX, 'ILC du 2e trimestre 2026, paru le 23/09/2026 (INSEE)'),
    ('tva', 'Loyer soumis à TVA', 'Oui', 'in'), ('tx', 'Paramètre : taux de TVA', 0.20, 'in', PCT, 'Taux normal'), ('seu', 'Paramètre : seuil d’alerte de variation', 0.25, 'in', PCT, 'Code de commerce, art. L145-39 – fiche 03, § 7'),
    (None, 'Résultat', None, 'sec'), ('nl', 'Nouveau loyer annuel HT', '=ROUND({loy}*{new}/{old},2)', 'out', EUR), ('tri', 'Nouveau loyer trimestriel HT', '=ROUND({nl}/4,2)', 'out', EUR), ('men', 'Nouveau loyer mensuel HT', '=ROUND({nl}/12,2)', 'out', EUR),
    ('tt', 'Nouveau loyer trimestriel TTC', '=IF({tva}="Oui",ROUND({tri}*(1+{tx}),2),{tri})', 'out', EUR), ('var', 'Variation de l’indice', '={new}/{old}-1', 'out', PCT), ('cum', 'Variation par rapport au loyer d’origine', '=IF({ori}>0,{nl}/{ori}-1,0)', 'out', PCT),
    ('a1', 'Contrôle', '=IF(ABS({cum})>{seu},"⚠ Variation de plus d’un quart depuis la dernière fixation : une révision judiciaire peut être demandée – alerter le responsable","✔ Variation inférieure au seuil d’alerte")', 'msg'),
    ('a2', 'Contrôle indice', '=IF({ind}="ICC","⚠ ICC : vérifier que le bail peut encore s’y référer (voir fiche 03)","✔ Indice "&{ind})', 'msg')])
dv_list(ws, K['ind'], ['ILC', 'ILAT', 'ICC']); dv_list(ws, K['tva'], ['Oui', 'Non'])
for k in ('a1', 'a2'): alert(ws, K[k], f'LEFT({K[k]},1)="⚠"', WABG); alert(ws, K[k], f'LEFT({K[k]},1)="✔"', OKBG)
RECAP += [('Révision ILC-ILAT', 'Nouveau loyer', 'Loyer × nouvel indice ÷ indice de base', '=ARRONDI(B7*B10/B9;2)')]

# ───────────────────────── 5. Prorata loyer
ws = sheet('Prorata loyer', 'Loyer d’un mois incomplet', 'Loyer dû = loyer mensuel × jours d’occupation ÷ nombre de jours retenu pour le mois. La méthode (jours réels ou 30 jours) dépend du bail et de l’usage de l’agence.')
r, K = block(ws, 5, [('loy', 'Loyer mensuel hors charges', 730.00, 'in', EUR), ('ch', 'Provision mensuelle de charges', 60.00, 'in', EUR), ('d1', 'Premier jour d’occupation dans le mois', D(2026, 3, 12), 'in', DATE, 'Jour d’entrée inclus'),
    ('d2', 'Dernier jour d’occupation dans le mois', D(2026, 3, 31), 'in', DATE, 'Jour de sortie inclus'), ('met', 'Méthode', 'Jours réels', 'in', None, '« Jours réels » du mois ou « 30 jours »'),
    ('jm', 'Jours du mois retenus', '=IF({met}="30 jours",30,DAY(EOMONTH({d1},0)))', 'out', INT), ('jo', 'Jours d’occupation', '=IF({met}="30 jours",MIN(30,{d2}-{d1}+1),{d2}-{d1}+1)', 'out', INT),
    ('pl', 'Loyer au prorata', '=ROUND({loy}*{jo}/{jm},2)', 'out', EUR), ('pc', 'Charges au prorata', '=ROUND({ch}*{jo}/{jm},2)', 'out', EUR), ('tot', 'Total dû pour le mois', '={pl}+{pc}', 'out', EUR),
    ('a', 'Contrôle', '=IF(OR({d2}<{d1},MONTH({d1})<>MONTH({d2}),YEAR({d1})<>YEAR({d2})),"✘ Les deux dates doivent être dans le même mois, dans l’ordre","✔ Dates cohérentes")', 'msg')])
dv_list(ws, K['met'], ['Jours réels', '30 jours']); alert(ws, K['a'], f'LEFT({K["a"]},1)="✘"', NOBG)
RECAP += [('Prorata loyer', 'Loyer au prorata', 'Loyer mensuel × jours d’occupation ÷ jours du mois', '=ARRONDI(B5*B11/B10;2)'), ('Prorata loyer', 'Jours du mois', 'Dernier jour du mois de la date', '=JOUR(FIN.MOIS(B7;0))')]

# ───────────────────────── 6. Prorata charges
ws = sheet('Prorata charges', 'Charges ou provisions sur une période incomplète', 'Montant = montant annuel × jours de la période ÷ jours de l’année (365 ou 366).')
r, K = block(ws, 5, [('an', 'Montant annuel', 1380.00, 'in', EUR, 'Charge annuelle, contrat d’entretien, assurance…'), ('d1', 'Début de la période', D(2026, 5, 15), 'in', DATE), ('d2', 'Fin de la période', D(2026, 12, 31), 'in', DATE),
    ('ja', 'Jours de l’année', '=DATE(YEAR({d1})+1,1,1)-DATE(YEAR({d1}),1,1)', 'out', INT), ('jp', 'Jours de la période', '={d2}-{d1}+1', 'out', INT), ('res', 'Montant au prorata', '=ROUND({an}*{jp}/{ja},2)', 'out', EUR),
    ('m12', 'Variante en mois entiers : nombre de mois', 8, 'in', INT), ('rm', 'Montant en douzièmes', '=ROUND({an}*{m12}/12,2)', 'out', EUR, 'À n’utiliser que si le bail ou l’usage retient le mois entier'),
    ('a', 'Contrôle', '=IF({d2}<{d1},"✘ La fin précède le début",IF(YEAR({d1})<>YEAR({d2}),"⚠ Période à cheval sur deux années : calculer chaque année séparément","✔ Dates cohérentes"))', 'msg')])
alert(ws, K['a'], f'LEFT({K["a"]},1)<>"✔"', WABG)
RECAP += [('Prorata charges', 'Prorata en jours', 'Montant annuel × jours de la période ÷ jours de l’année', '=ARRONDI(B5*B9/B8;2)')]

# ───────────────────────── 7. TEOM
ws = sheet('TEOM', 'Taxe d’enlèvement des ordures ménagères à récupérer', 'La TEOM figure sur l’avis de taxe foncière du propriétaire. Part récupérable = TEOM du lot × jours d’occupation ÷ jours de l’année.')
r, K = block(ws, 5, [('ann', 'Année de la taxe', 2026, 'in', INT), ('teo', 'TEOM du lot (ligne de l’avis de taxe foncière)', 186.00, 'in', EUR, 'Montant de la colonne « taxe ordures ménagères », hors frais de gestion'),
    ('fra', 'Frais de gestion inclus dans le montant saisi', 0.00, 'in', EUR, 'S’ils sont inclus dans le montant saisi, les indiquer ici pour les retirer (voir fiche 03)'),
    ('tan', 'Tantièmes du lot (si avis commun à plusieurs lots)', 1, 'in', INT), ('tot', 'Total des tantièmes', 1, 'in', INT),
    ('d1', 'Début d’occupation dans l’année', D(2026, 1, 1), 'in', DATE), ('d2', 'Fin d’occupation dans l’année', D(2026, 8, 20), 'in', DATE),
    ('bas', 'TEOM récupérable du lot pour l’année', '=IF({tot}>0,ROUND(({teo}-{fra})*{tan}/{tot},2),0)', 'out', EUR), ('ja', 'Jours de l’année', '=DATE({ann}+1,1,1)-DATE({ann},1,1)', 'out', INT),
    ('jo', 'Jours d’occupation', '=MAX(0,MIN({d2},DATE({ann},12,31))-MAX({d1},DATE({ann},1,1))+1)', 'out', INT), ('res', 'TEOM à récupérer auprès du locataire', '=ROUND({bas}*{jo}/{ja},2)', 'out', EUR),
    ('a', 'Contrôle', '=IF(OR(YEAR({d1})<>{ann},YEAR({d2})<>{ann}),"⚠ Dates hors de l’année de la taxe : seule la partie dans l’année est comptée","✔ Dates dans l’année de la taxe")', 'msg')])
alert(ws, K['a'], f'LEFT({K["a"]},1)="⚠"', WABG)
RECAP += [('TEOM', 'Part récupérable', '(TEOM − frais de gestion) × jours d’occupation ÷ jours de l’année', '=ARRONDI(B12*B14/B13;2)')]

# ───────────────────────── 8. Restitution DG
ws = sheet('Restitution DG', 'Restitution du dépôt de garantie – décompte de sortie', 'Solde à restituer = dépôt versé − sommes restant dues − retenues justifiées (après vétusté) − provision éventuelle. Chaque retenue doit être justifiée par une pièce.', (40, 16, 14, 16, 16, 40))
r, K = block(ws, 5, [(None, 'Dossier', None, 'sec'), ('dg', 'Dépôt de garantie versé', 650.00, 'in', EUR), ('loy', 'Loyer mensuel hors charges (dernier loyer)', 656.80, 'in', EUR, 'Sert au calcul de la majoration de retard'),
    ('cle', 'Date de remise des clés', D(2026, 10, 15), 'in', DATE, 'Point de départ du délai'), ('edl', 'État des lieux de sortie conforme à l’entrée', 'Non', 'in', None, 'Oui = aucune différence imputable'),
    ('p1', 'Paramètre : délai si conforme (mois)', 1, 'in', INT, 'Loi du 6 juillet 1989, art. 22'), ('p2', 'Paramètre : délai si non conforme (mois)', 2, 'in', INT, 'Loi du 6 juillet 1989, art. 22'),
    ('pm', 'Paramètre : majoration par mois de retard', 0.10, 'in', PCT, '% du loyer mensuel hors charges par mois de retard commencé – art. 22'),
    ('lim', 'Date limite de restitution', '=EDATE({cle},IF({edl}="Oui",{p1},{p2}))', 'out', DATE)])
ws.cell(r, 1, 'Sommes à déduire').font = Font(bold=True, size=12, color=NAVY); r += 1
heads(ws, r, ['Nature', '✎ Montant justifié', '✎ Vétusté appliquée (%)', '■ Montant retenu', '✎ Justificatif détenu', 'Commentaire']); r += 1
lines = [('Loyers et charges restant dus', 180.00, 0, 'Oui'), ('Régularisation de charges arrêtée', 72.40, 0, 'Oui'), ('Réparation locative 1 (devis ou facture)', 240.00, 0.40, 'Oui'),
         ('Réparation locative 2', 0, 0, 'Non'), ('Réparation locative 3', 0, 0, 'Non'), ('Nettoyage (facture)', 0, 0, 'Non'), ('Clés ou badges non restitués', 0, 0, 'Non'), ('Autre retenue', 0, 0, 'Non')]
f0 = r
for nm, m, v, j in lines:
    ws.cell(r, 1, nm).border = BOX; c = ws.cell(r, 2, m); style(c, 'in', EUR); dv_num(ws, c.coordinate); c = ws.cell(r, 3, v); style(c, 'in', '0 %')
    c = ws.cell(r, 4, f'=IF(E{r}="Oui",ROUND(B{r}*(1-C{r}),2),0)'); style(c, 'out', EUR); c = ws.cell(r, 5, j); style(c, 'in'); dv_list(ws, c.coordinate, ['Oui', 'Non'])
    ws.cell(r, 6, f'=IF(AND(B{r}>0,E{r}<>"Oui"),"✘ Sans justificatif : retenue non comptée","")').font = Font(color='B3261E', bold=True, size=9); r += 1
ws.cell(r, 1, 'Total des retenues').font = Font(bold=True); c = ws.cell(r, 4, f'=SUM(D{f0}:D{r-1})'); style(c, 'out', EUR); K['ret'] = f'$D${r}'; r += 2
r, K = block(ws, r, [(None, 'Copropriété', None, 'sec'), ('cop', 'Provision conservée jusqu’à l’arrêté des comptes', 'Non', 'in', None, 'Immeuble collectif, comptes de l’année non arrêtés'),
    ('pc', 'Paramètre : plafond de la provision', 0.20, 'in', PCT, '% du dépôt de garantie – art. 22'), ('prv', 'Provision conservée', '=IF({cop}="Oui",ROUND({dg}*{pc},2),0)', 'out', EUR),
    (None, 'Résultat', None, 'sec'), ('sol', 'Solde', '=ROUND({dg}-{ret}-{prv},2)', 'out', EUR), ('msg', 'Lecture', '=IF({sol}>=0,"À restituer au locataire : "&FIXED({sol},2)&" €","Le locataire reste devoir : "&FIXED(-{sol},2)&" €")', 'msg'),
    (None, 'Retard de restitution', None, 'sec'), ('dre', 'Date de restitution effective ou prévue', D(2026, 12, 20), 'in', DATE),
    ('mr', 'Mois de retard commencés', '=IF({dre}>{lim},DATEDIF({lim},{dre},"m")+IF(EDATE({lim},DATEDIF({lim},{dre},"m"))<{dre},1,0),0)', 'out', INT, 'Tout mois commencé compte'),
    ('maj', 'Majoration de retard due au locataire', '=IF({sol}>0,ROUND({loy}*{pm}*{mr},2),0)', 'out', EUR, 'Vérifier les cas d’exclusion (adresse non communiquée par le locataire) – fiche 04'),
    ('a', 'Alerte', '=IF({dre}>{lim},"✘ Date limite dépassée de "&{mr}&" mois commencé(s) : majoration à prévoir, alerter le responsable","✔ Restitution dans le délai")', 'msg')], K)
dv_list(ws, K['edl'], ['Oui', 'Non']); dv_list(ws, K['cop'], ['Oui', 'Non']); alert(ws, K['a'], f'LEFT({K["a"]},1)="✘"', NOBG); alert(ws, K['a'], f'LEFT({K["a"]},1)="✔"', OKBG)
RECAP += [('Restitution DG', 'Date limite', 'Remise des clés + 1 mois (conforme) ou 2 mois (non conforme)', '=MOIS.DECALER(B8;SI(B9="Oui";1;2))'), ('Restitution DG', 'Retenue après vétusté', 'Montant justifié × (1 − taux de vétusté)', '=ARRONDI(B17*(1-C17);2)'),
          ('Restitution DG', 'Solde', 'Dépôt − retenues − provision', '=ARRONDI(dépôt-retenues-provision;2)'), ('Restitution DG', 'Majoration de retard', 'Loyer mensuel hors charges × 10 % × mois de retard commencés', '=ARRONDI(loyer*10%*mois;2)')]

# ───────────────────────── 9. Vétusté
ws = sheet('Vétusté', 'Vétusté – part restant à la charge du locataire', 'Abattement linéaire après une période de franchise, avec une part résiduelle minimale. Les durées sont celles de la grille annexée au bail s’il y en a une ; à défaut, elles sont indicatives et discutables.')
r, K = block(ws, 5, [('el', 'Élément concerné', 'Peinture du séjour', 'in'), ('cout', 'Coût de remise en état (devis ou facture)', 900.00, 'in', EUR), ('dv', 'Durée de vie retenue (années)', 7, 'in', INT, 'Grille de vétusté du bail. Sinon valeur indicative, non légale'),
    ('fr', 'Franchise (années sans abattement)', 1, 'in', INT, 'Selon la grille'), ('res', 'Part résiduelle minimale à la charge du locataire', 0.15, 'in', PCT, 'Selon la grille'),
    ('d0', 'Date de pose ou de dernière réfection', D(2021, 6, 1), 'in', DATE, 'À défaut : date d’entrée, si l’état des lieux mentionne « neuf »'), ('d1', 'Date de l’état des lieux de sortie', D(2026, 10, 15), 'in', DATE),
    ('age', 'Âge de l’élément (années)', '=ROUND(({d1}-{d0})/365.25,2)', 'out', '0.00'), ('ta', 'Taux d’abattement annuel', '=IF({dv}>{fr},(1-{res})/({dv}-{fr}),0)', 'out', PCT),
    ('vet', 'Taux de vétusté appliqué', '=MIN(1-{res},MAX(0,({age}-{fr})*{ta}))', 'out', PCT), ('pl', 'Part à la charge du locataire', '=ROUND({cout}*(1-{vet}),2)', 'out', EUR), ('pb', 'Part restant au bailleur', '={cout}-{pl}', 'out', EUR),
    ('a', 'Rappel', '=IF({vet}>=1-{res},"⚠ Élément en fin de vie : seule la part résiduelle peut être demandée, et seulement si la dégradation est imputable au locataire","✔ Abattement de "&ROUND({vet}*100,0)&" % appliqué")', 'msg')])
alert(ws, K['a'], f'LEFT({K["a"]},1)="⚠"', WABG)
RECAP += [('Vétusté', 'Taux de vétusté', '(Âge − franchise) × (1 − part résiduelle) ÷ (durée de vie − franchise), plafonné', '=MIN(1-B9;MAX(0;(B12-B8)*B13))'), ('Vétusté', 'Part du locataire', 'Coût × (1 − taux de vétusté)', '=ARRONDI(B6*(1-B14);2)')]

# ───────────────────────── 10. Honoraires
ws = sheet('Honoraires', 'Honoraires de gestion et de location', 'Honoraires de gestion = base × taux du mandat. Honoraires de location : la part du locataire est plafonnée au m² et ne peut dépasser la moitié du prix.')
r, K = block(ws, 5, [(None, 'Honoraires de gestion (mandat)', None, 'sec'), ('bas', 'Base du mois (encaissé ou quittancé selon le mandat)', 730.00, 'in', EUR), ('tx', 'Taux HT prévu au mandat', 0.06, 'in', PCT),
    ('tva', 'Paramètre : taux de TVA', 0.20, 'in', PCT), ('ht', 'Honoraires HT', '=ROUND({bas}*{tx},2)', 'out', EUR), ('tv', 'TVA', '=ROUND({ht}*{tva},2)', 'out', EUR), ('ttc', 'Honoraires TTC', '={ht}+{tv}', 'out', EUR),
    (None, 'Honoraires de location – part du locataire (habitation)', None, 'sec'), ('m2', 'Surface habitable (m²)', 42.00, 'in', IDX),
    ('pv', 'Paramètre : plafond visite, dossier, bail (€ TTC/m²)', 10.09, 'in', EUR, '2026 : 12,10 € zone très tendue, 10,09 € zone tendue, 8,07 € ailleurs (Service-Public F375). À confirmer pour la commune – fiche 03, § 6'),
    ('pe', 'Paramètre : plafond état des lieux d’entrée (€ TTC/m²)', 3.03, 'in', EUR, '2026 : 3,03 € partout (Service-Public F375)'), ('ft', 'Prix TTC total de ces prestations (bailleur + locataire)', 1100.00, 'in', EUR, 'Barème de l’agence'),
    ('fl', 'Part TTC prévue pour le locataire', 550.00, 'in', EUR, 'Barème de l’agence'), ('max', 'Plafond au m² pour le locataire', '=ROUND({m2}*({pv}+{pe}),2)', 'out', EUR), ('moi', 'Moitié du prix total', '=ROUND({ft}/2,2)', 'out', EUR),
    ('ok', 'Montant facturable au locataire', '=MIN({fl},{max},{moi})', 'out', EUR), ('pb', 'Part restant au bailleur', '={ft}-{ok}', 'out', EUR),
    ('a', 'Contrôle', '=IF({fl}>{max},"✘ Part supérieure au plafond au m² : limiter à "&FIXED({max},2)&" €",IF({fl}>{moi},"✘ Le locataire ne peut pas payer plus de la moitié","✔ Montant conforme aux deux plafonds"))', 'msg')])
alert(ws, K['a'], f'LEFT({K["a"]},1)="✘"', NOBG); alert(ws, K['a'], f'LEFT({K["a"]},1)="✔"', OKBG)
RECAP += [('Honoraires', 'Honoraires de gestion HT', 'Base × taux', '=ARRONDI(B6*B7;2)'), ('Honoraires', 'Plafond locataire', 'Le plus faible de : part prévue, surface × plafonds au m², moitié du prix total', '=MIN(part;ARRONDI(surface*(plafond1+plafond2);2);total/2)')]

# ───────────────────────── 11. HT-TVA-TTC
ws = sheet('HT-TVA-TTC', 'Conversions HT, TVA, TTC', 'Trois calculs indépendants. Le taux est modifiable.')
r, K = block(ws, 5, [('tx', 'Taux de TVA', 0.20, 'in', PCT), (None, 'Du HT vers le TTC', None, 'sec'), ('ht', 'Montant HT', 100.00, 'in', EUR), ('t1', 'TVA', '=ROUND({ht}*{tx},2)', 'out', EUR), ('c1', 'Montant TTC', '={ht}+{t1}', 'out', EUR),
    (None, 'Du TTC vers le HT', None, 'sec'), ('ttc', 'Montant TTC', 120.00, 'in', EUR), ('h2', 'Montant HT', '=ROUND({ttc}/(1+{tx}),2)', 'out', EUR), ('t2', 'TVA', '={ttc}-{h2}', 'out', EUR),
    (None, 'De la TVA vers le HT', None, 'sec'), ('tv', 'Montant de TVA', 20.00, 'in', EUR), ('h3', 'Montant HT', '=IF({tx}>0,ROUND({tv}/{tx},2),0)', 'out', EUR), ('c3', 'Montant TTC', '={h3}+{tv}', 'out', EUR)])
RECAP += [('HT-TVA-TTC', 'TTC', 'HT × (1 + taux)', '=ARRONDI(B7*(1+B5);2)'), ('HT-TVA-TTC', 'HT depuis TTC', 'TTC ÷ (1 + taux)', '=ARRONDI(B11/(1+B5);2)'), ('HT-TVA-TTC', 'TVA depuis TTC', 'TTC − HT', '=B11-B12')]

# ───────────────────────── 12. Reversement propriétaire
ws = sheet('Reversement propriétaire', 'Montant à reverser au propriétaire', 'Reversement = solde créditeur disponible du compte propriétaire, après honoraires, factures et sommes à conserver. Les sommes qui n’appartiennent pas au propriétaire ne se reversent pas.')
r, K = block(ws, 5, [(None, 'Entrées de la période', None, 'sec'), ('rep', 'Solde reporté du compte propriétaire', 0.00, 'in', EUR, 'Créditeur en positif, débiteur en négatif'), ('loy', 'Loyers encaissés', 730.00, 'in', EUR), ('ch', 'Provisions de charges encaissées', 60.00, 'in', EUR),
    ('aut', 'Autres encaissements revenant au propriétaire', 0.00, 'in', EUR), (None, 'Sorties de la période', None, 'sec'), ('hon', 'Honoraires de gestion TTC', 52.56, 'in', EUR, 'Onglet « Honoraires »'),
    ('ass', 'Assurances facturées (loyers impayés, PNO…) TTC', 18.25, 'in', EUR), ('fac', 'Factures fournisseurs payées', 145.00, 'in', EUR), ('syn', 'Appels de fonds du syndic payés', 0.00, 'in', EUR),
    (None, 'Sommes à conserver', None, 'sec'), ('dg', 'Dépôt de garantie conservé par l’agence', 0.00, 'in', EUR, 'Selon le mandat : conservé ou reversé'), ('res', 'Réserve prévue au mandat (travaux, charges)', 100.00, 'in', EUR),
    (None, 'Résultat', None, 'sec'), ('dis', 'Disponible', '=ROUND({rep}+{loy}+{ch}+{aut}-{hon}-{ass}-{fac}-{syn}-{dg}-{res},2)', 'out', EUR), ('rev', 'Montant à reverser', '=MAX(0,{dis})', 'out', EUR),
    ('a', 'Contrôle', '=IF({dis}<0,"✘ Compte insuffisant : aucun reversement, ne jamais avancer de fonds – alerter le responsable","✔ Reversement possible : "&FIXED({rev},2)&" €")', 'msg')])
alert(ws, K['a'], f'LEFT({K["a"]},1)="✘"', NOBG); alert(ws, K['a'], f'LEFT({K["a"]},1)="✔"', OKBG)
RECAP += [('Reversement propriétaire', 'Disponible', 'Report + encaissements − honoraires − factures − sommes conservées', '=ARRONDI(B6+B7+B8+B9-B11-B12-B13-B14-B16-B17;2)')]

# ───────────────────────── 13. Échéancier
ws = sheet('Échéancier', 'Plan d’apurement d’une dette locative', 'Mensualités égales, la dernière absorbe l’écart d’arrondi. L’échéancier s’ajoute au loyer courant ; il doit être accepté par écrit et, selon le mandat, validé par le propriétaire.', (30, 18, 18, 18, 30))
r, K = block(ws, 5, [('det', 'Dette à apurer', 1460.00, 'in', EUR), ('nb', 'Nombre de mensualités (1 à 36)', 8, 'in', INT), ('d1', 'Date de la première échéance', D(2027, 1, 5), 'in', DATE),
    ('men', 'Mensualité', '=IF({nb}>0,ROUNDDOWN({det}/{nb},2),0)', 'out', EUR), ('der', 'Dernière mensualité', '=ROUND({det}-{men}*({nb}-1),2)', 'out', EUR), ('loy', 'Loyer courant charges comprises', 790.00, 'in', EUR),
    ('tot', 'Total mensuel à payer pendant le plan', '={loy}+{men}', 'out', EUR)])
d = DataValidation(type='whole', operator='between', formula1='1', formula2='36', showErrorMessage=True, error='Entre 1 et 36 mensualités.'); ws.add_data_validation(d); d.add(K['nb'])
heads(ws, r, ['N° d’échéance', 'Date', 'Montant', 'Reste dû après paiement', '✎ Payé le']); r += 1
for i in range(1, 37):
    cond = f'{i}<={K["nb"]}'
    for col, f, fmt in ((1, f'=IF({cond},{i},"")', INT), (2, f'=IF({cond},EDATE({K["d1"]},{i-1}),"")', DATE), (3, f'=IF({cond},IF({i}={K["nb"]},{K["der"]},{K["men"]}),"")', EUR),
                        (4, f'=IF({cond},ROUND({K["det"]}-{K["men"]}*MIN({i},{K["nb"]}-1)-IF({i}={K["nb"]},{K["der"]},0),2),"")', EUR)):
        c = ws.cell(r, col, f); style(c, 'out', fmt); c.font = Font(bold=False)
    style(ws.cell(r, 5), 'in', DATE); r += 1
RECAP += [('Échéancier', 'Mensualité', 'Dette ÷ nombre de mensualités, arrondie au centime inférieur', '=ARRONDI.INF(B5/B6;2)'), ('Échéancier', 'Dernière mensualité', 'Dette − mensualité × (nombre − 1)', '=ARRONDI(B5-B8*(B6-1);2)')]

# ───────────────────────── 14. Suivi impayés
ws = sheet('Suivi impayés', 'Suivi des impayés', 'Une ligne par échéance impayée. L’ancienneté est calculée à la date du jour. Les seuils de relance sont ceux de la procédure de l’agence : ils ne sont pas fixés par la loi.', (24, 14, 14, 14, 14, 12, 30, 18, 30))
r, K = block(ws, 5, [('s1', 'Paramètre agence : relance simple à partir de (jours)', 8, 'in', INT, 'Procédure interne'), ('s2', 'Paramètre agence : relance ferme à partir de (jours)', 15, 'in', INT, 'Procédure interne'),
    ('s3', 'Paramètre agence : mise en demeure à partir de (jours)', 30, 'in', INT, 'Procédure interne'), ('s4', 'Paramètre agence : dossier contentieux à partir de (jours)', 60, 'in', INT, 'Procédure interne ; délais légaux en fiche 08'),
    ('auj', 'Date du jour', '=TODAY()', 'out', DATE)])
heads(ws, r, ['✎ Locataire (référence anonymisée)', '✎ Échéance', '✎ Montant appelé', '✎ Montant réglé', '■ Reste dû', '■ Jours de retard', '■ Action attendue', '✎ Garantie (Visale, GLI, caution, aucune)', '✎ Dernière action et date']); r += 1
ex = [('LOC-A (fictif)', D(2026, 12, 1), 790, 790, 'Aucune'), ('LOC-B (fictif)', D(2026, 12, 1), 656.8, 300, 'Caution'), ('LOC-C (fictif)', D(2026, 11, 1), 912, 0, 'Visale'), ('LOC-D (fictif)', D(2026, 9, 1), 1240, 0, 'GLI')]
f0 = r
for i in range(40):
    e = ex[i] if i < len(ex) else (None,) * 5
    for col, v, fmt in ((1, e[0], None), (2, e[1], DATE), (3, e[2], EUR), (4, e[3], EUR)): style(ws.cell(r, col, v), 'in', fmt)
    c = ws.cell(r, 5, f'=IF(C{r}="","",ROUND(C{r}-D{r},2))'); style(c, 'out', EUR)
    c = ws.cell(r, 6, f'=IF(OR(C{r}="",E{r}<=0),"",MAX(0,{K["auj"]}-B{r}))'); style(c, 'out', INT)
    c = ws.cell(r, 7, f'=IF(C{r}="","",IF(E{r}<=0,"✔ Soldé",IF(F{r}>={K["s4"]},"✘ Contentieux / garantie",IF(F{r}>={K["s3"]},"⚠ Mise en demeure",IF(F{r}>={K["s2"]},"⚠ Relance ferme",IF(F{r}>={K["s1"]},"Relance simple","Surveiller"))))))'); style(c, 'out')
    c = ws.cell(r, 8, e[4]); style(c, 'in'); dv_list(ws, c.coordinate, ['Aucune', 'Caution', 'Visale', 'GLI', 'Autre']); style(ws.cell(r, 9), 'in'); r += 1
alert(ws, f'G{f0}:G{r-1}', f'LEFT(G{f0},1)="✘"', NOBG); alert(ws, f'G{f0}:G{r-1}', f'LEFT(G{f0},1)="⚠"', WABG); alert(ws, f'G{f0}:G{r-1}', f'LEFT(G{f0},1)="✔"', OKBG)
ws.cell(r, 1, 'Total restant dû').font = Font(bold=True); c = ws.cell(r, 5, f'=SUM(E{f0}:E{r-1})'); style(c, 'out', EUR)
RECAP += [('Suivi impayés', 'Jours de retard', 'Date du jour − date d’échéance', '=MAX(0;AUJOURDHUI()-B12)'), ('Suivi impayés', 'Reste dû', 'Montant appelé − montant réglé', '=ARRONDI(C12-D12;2)')]

# ───────────────────────── 15. Contrôle rapprochement
ws = sheet('Contrôle rapprochement', 'Rapprochement bancaire et contrôle des fonds mandants', 'Solde du relevé corrigé des opérations en suspens = solde du compte banque en comptabilité. Tout écart s’explique ligne à ligne, jamais par une écriture d’équilibre.')
r, K = block(ws, 5, [(None, 'Rapprochement à la date d’arrêté', None, 'sec'), ('dat', 'Date d’arrêté', D(2026, 11, 30), 'in', DATE), ('rel', 'Solde du relevé bancaire', 48250.30, 'in', EUR, 'Créditeur en positif'),
    ('enc', 'Encaissements comptabilisés non encore crédités par la banque', 1580.00, 'in', EUR, 'Chèques remis, virements du dernier jour'), ('dec', 'Paiements comptabilisés non encore débités par la banque', 2310.50, 'in', EUR, 'Chèques émis non présentés, virements en cours'),
    ('bnc', 'Crédits en banque non comptabilisés', 656.80, 'in', EUR, 'Virements non identifiés : à affecter'), ('dnc', 'Débits en banque non comptabilisés', 23.40, 'in', EUR, 'Frais, rejets de prélèvement : à saisir'),
    ('cpt', 'Solde du compte banque en comptabilité', 46886.40, 'in', EUR, 'Débiteur en positif (la banque est un actif)'),
    ('the', 'Solde comptable attendu', '=ROUND({rel}+{enc}-{dec}-{bnc}+{dnc},2)', 'out', EUR), ('ec', 'Écart', '=ROUND({cpt}-{the},2)', 'out', EUR),
    ('a', 'Contrôle', '=IF({ec}=0,"✔ Rapprochement juste",IF(ABS({ec})<1,"⚠ Écart de centimes : rechercher une erreur de saisie","✘ Écart de "&FIXED({ec},2)&" € : rechercher les opérations non pointées"))', 'msg'),
    (None, 'Contrôle des fonds mandants', None, 'sec'), ('cre', 'Total des soldes créditeurs des mandants et locataires', 45120.00, 'in', EUR, 'Balance des comptes de tiers'), ('deb', 'Total des soldes débiteurs des propriétaires', 0.00, 'in', EUR, 'Doit rester nul : un propriétaire débiteur est une avance de fonds'),
    ('gf', 'Montant de la garantie financière de l’agence', 300000.00, 'in', EUR, 'Attestation du garant'), ('cou', 'Couverture bancaire des fonds détenus', '=ROUND({cpt}-{cre},2)', 'out', EUR, 'Doit être positif ou nul'),
    ('b', 'Contrôle fonds', '=IF({cou}<0,"✘ Fonds détenus non couverts par la banque : alerter immédiatement le responsable",IF({deb}>0,"✘ Compte propriétaire débiteur : à régulariser","✔ Fonds mandants couverts"))', 'msg'),
    ('c', 'Contrôle garantie', '=IF({cre}>{gf},"✘ Fonds détenus supérieurs à la garantie financière : alerter le responsable","✔ Fonds détenus inférieurs à la garantie")', 'msg')])
for k in 'abc': alert(ws, K[k], f'LEFT({K[k]},1)="✘"', NOBG); alert(ws, K[k], f'LEFT({K[k]},1)="⚠"', WABG); alert(ws, K[k], f'LEFT({K[k]},1)="✔"', OKBG)
RECAP += [('Contrôle rapprochement', 'Solde comptable attendu', 'Relevé + encaissements en suspens − paiements en suspens − crédits non comptabilisés + débits non comptabilisés', '=ARRONDI(B7+B8-B9-B10+B11;2)')]

# ───────────────────────── 16. Récap formules
ws = sheet('Récap formules', 'Récapitulatif des formules', 'Formules en clair et en Excel français. Les références de cellules renvoient à l’onglet cité ; dans un classeur vierge, adaptez-les.', (26, 30, 62, 52))
heads(ws, 5, ['Onglet', 'Calcul', 'Formule en clair', 'Formule Excel (version française)'])
for i, row in enumerate(RECAP, 6):
    for j, v in enumerate(row, 1):
        c = ws.cell(i, j, v if j < 4 else "'" + v if False else v); c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical='top')
        if j == 4: c.font = Font(name='Consolas', size=9); c.data_type = 's'
        if i % 2: c.fill = PatternFill('solid', fgColor=GREY)
r = 6 + len(RECAP) + 1
for t in ['Fonctions utilisées : ARRONDI, ARRONDI.INF, MIN, MAX, SI, ET, OU, MOIS.DECALER, FIN.MOIS, JOUR, MOIS, ANNEE, DATE, DATEDIF, AUJOURDHUI, SOMME, CTXT, GAUCHE.',
          'Arrondi : chaque montant est arrondi au centime par ARRONDI(…;2) dès son calcul, comme sur un avis d’échéance.']:
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4); ws.cell(r, 1, t).alignment = Alignment(wrap_text=True); ws.row_dimensions[r].height = 30; r += 1

wb.move_sheet('Récap formules', 0); wb.move_sheet('Récap formules', len(wb.sheetnames))
out = __file__.rsplit('/outils/', 1)[0] + '/livrables/Classeur_Calculs-gestion-locative.xlsx'
wb.save(out); print(out, wb.sheetnames, len(wb.sheetnames))
