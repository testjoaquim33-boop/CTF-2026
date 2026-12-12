// Bibliothèque commune de mise en page du manuel (docx-js). Charte : bleu marine / bleu clair / gris / vert / rouge / orange.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const D = require('docx');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun, Header, Footer, AlignmentType,
  LevelFormat, HeadingLevel, BorderStyle, WidthType, ShadingType, VerticalAlign, PageNumber, PageBreak, TabStopType,
  Bookmark, InternalHyperlink, ExternalHyperlink, TableLayoutType } = D;

const C = { navy: '1B2A56', blue: '2E6DB4', light: 'DCEBFA', grey: 'F2F4F7', mid: 'C9D1DC', green: '1E7B45', greenBg: 'E4F4EA',
  red: 'B3261E', redBg: 'FBE7E5', orange: 'B85C00', orangeBg: 'FDEFD9', text: '1F2933', white: 'FFFFFF' };
const FONT = 'Calibri', SYM = 'DejaVu Sans', MONO = 'DejaVu Sans Mono';
const W = 9638; // largeur utile A4 avec marges de 2 cm (en DXA)
const IMG = path.join(__dirname, '..', 'images');
let listInstance = 0, bmId = 0;
const heads = []; // titres collectés pour le sommaire

// **gras**, `code`, [[lien|url]]
function rich(text, o = {}) {
  const out = []; const re = /(\*\*[^*]+\*\*|`[^`]+`|\[\[[^\]]+\]\])/g; let last = 0, m;
  const base = { font: FONT, size: o.size || 22, color: o.color || C.text, bold: o.bold, italics: o.italics };
  const push = (t, extra = {}) => { if (t) out.push(new TextRun({ ...base, ...extra, text: t })); };
  while ((m = re.exec(text))) {
    push(text.slice(last, m.index)); const tok = m[0];
    if (tok.startsWith('**')) push(tok.slice(2, -2), { bold: true });
    else if (tok.startsWith('`')) push(tok.slice(1, -1), { font: MONO, size: (o.size || 22) - 3, color: C.navy });
    else { const [lab, url] = tok.slice(2, -2).split('|'); out.push(new ExternalHyperlink({ link: url || lab, children: [new TextRun({ ...base, text: lab, color: C.blue, underline: {} })] })); }
    last = m.index + tok.length;
  }
  push(text.slice(last)); return out;
}
const p = (text, o = {}) => new Paragraph({ children: rich(text, o), spacing: { before: o.before ?? 60, after: o.after ?? 100, line: 276 }, alignment: o.align, keepNext: o.keepNext, indent: o.indent });
function head(level, text, o = {}) {
  const id = 'h' + (++bmId); heads.push({ level, text, id });
  return new Paragraph({ heading: [HeadingLevel.HEADING_1, HeadingLevel.HEADING_2, HeadingLevel.HEADING_3][level - 1], pageBreakBefore: o.breakBefore,
    children: [new Bookmark({ id, children: [new TextRun({ text })] })],
    border: level === 1 ? { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.blue, space: 4 } } : undefined });
}
const h1 = (t, o) => head(1, t, { breakBefore: true, ...o }), h2 = (t, o) => head(2, t, o), h3 = (t, o) => head(3, t, o);
function list(items, ref) { const instance = ++listInstance; return items.map(t => new Paragraph({ children: rich(t), numbering: { reference: ref, level: 0, instance }, spacing: { before: 20, after: 40, line: 264 } })); }
const bul = items => list(items, 'bul'), num = items => list(items, 'num');
const check = items => items.map(t => new Paragraph({ children: [new TextRun({ text: '☐  ', font: SYM, size: 24, color: C.navy }), ...rich(t)], spacing: { before: 30, after: 50 }, indent: { left: 400, hanging: 400 } }));
const br = () => new Paragraph({ children: [new PageBreak()] });
const sp = (n = 80) => new Paragraph({ children: [], spacing: { before: 0, after: n } });

const KIND = {
  info: ['ℹ', 'INFORMATION', C.blue, C.light], ok: ['✔', 'AUTORISÉ', C.green, C.greenBg], verif: ['✔', 'VÉRIFIÉ DANS LA DOCUMENTATION OFFICIELLE', C.green, C.greenBg],
  no: ['✖', 'INTERDIT', C.red, C.redBg], warn: ['⚠', 'POINT DE VIGILANCE', C.orange, C.orangeBg], cond: ['⚠', 'SOUMIS À CONDITIONS', C.orange, C.orangeBg],
  key: ['★', 'À RETENIR', C.navy, C.grey], ask: ['✎', 'À COMPLÉTER / À VALIDER AVEC VOTRE AGENCE', C.orange, C.orangeBg],
  ex: ['▶', 'EXEMPLE', C.blue, C.grey], err: ['✖', 'ERREUR FRÉQUENTE', C.red, C.redBg], fic: ['◆', 'EXEMPLE PÉDAGOGIQUE – DOCUMENT FICTIF', C.navy, C.grey],
};
const cellBorder = (color = C.mid) => { const b = { style: BorderStyle.SINGLE, size: 4, color }; return { top: b, bottom: b, left: b, right: b }; };
function toParas(v, size = 20) { // chaîne, tableau de chaînes (puces), ou objets docx déjà construits
  if (v == null) return [p('—', { size })];
  if (typeof v === 'string') return [p(v, { size, before: 20, after: 40 })];
  const instance = ++listInstance;
  return v.map(x => typeof x === 'string' ? new Paragraph({ children: rich(x, { size }), numbering: { reference: 'bul', level: 0, instance }, spacing: { before: 10, after: 20 } }) : x);
}
function box(kind, title, body) {
  const [ic, lab, col, bg] = KIND[kind];
  const titleRuns = [new TextRun({ text: ic + '  ', font: SYM, size: 22, color: col, bold: true }), new TextRun({ text: lab + (title ? ' — ' + title : ''), font: FONT, size: 21, bold: true, color: col })];
  const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  return [new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], rows: [new TableRow({ cantSplit: true, children: [new TableCell({
    width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: bg, color: 'auto' }, margins: { top: 90, bottom: 90, left: 160, right: 140 },
    borders: { top: none, bottom: none, right: none, left: { style: BorderStyle.SINGLE, size: 36, color: col } },
    children: [new Paragraph({ children: titleRuns, spacing: { before: 0, after: 60 }, keepNext: true }), ...toParas(body, 21)] })] })] }), sp(120)];
}
function table(headRow, rows, widths, o = {}) {
  const tot = widths.reduce((a, b) => a + b, 0); const cw = widths.map(w => Math.round(w * W / tot)); cw[cw.length - 1] += W - cw.reduce((a, b) => a + b, 0);
  const size = o.size || 19;
  const mk = (v, i, isHead, zebra, fill, kn) => new TableCell({ width: { size: cw[i], type: WidthType.DXA }, borders: cellBorder(), verticalAlign: VerticalAlign.TOP,
    margins: { top: 50, bottom: 50, left: 80, right: 80 },
    shading: { type: ShadingType.CLEAR, color: 'auto', fill: isHead ? C.navy : (fill || (zebra ? C.grey : C.white)) },
    children: isHead ? [new Paragraph({ children: [new TextRun({ text: String(v), font: FONT, size, bold: true, color: C.white })], spacing: { before: 0, after: 0 }, keepNext: !!o.keep })]
      : (typeof v === 'string' ? [new Paragraph({ children: rich(v, { size, bold: o.boldFirst && i === 0 }), spacing: { before: 0, after: 0 }, keepNext: kn })] : toParas(v, size)) });
  const FILL = { V: C.greenBg, R: C.redBg, O: C.orangeBg, B: C.light };
  return [new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: cw, layout: TableLayoutType.FIXED, rows: [
    new TableRow({ tableHeader: true, cantSplit: true, children: headRow.map((v, i) => mk(v, i, true)) }),
    ...rows.map((r, ri) => { let fill; let cells = r; if (!Array.isArray(r)) { fill = FILL[r.fill]; cells = r.cells; }
      return new TableRow({ cantSplit: true, children: cells.map((v, i) => mk(v, i, false, ri % 2 === 1, fill && i === (o.fillCol ?? 0) ? fill : undefined, !!o.keep && ri < rows.length - 1)) }); })] }), sp(140)];
}
// Fiche de procédure en 15 points (structure D de la demande)
const PROC = ['Objectif', 'Conditions préalables', 'Documents nécessaires', 'Chemin d’accès dans LSC', 'Boutons à utiliser', 'Champs à renseigner', 'Étapes détaillées',
  'Informations à vérifier', 'Contrôles avant validation', 'Conséquences comptables', 'Résultat attendu', 'Erreurs fréquentes', 'Méthode de correction', 'Exemple concret'];
const PKEY = ['objectif', 'prealables', 'documents', 'chemin', 'boutons', 'champs', 'etapes', 'verifier', 'controles', 'compta', 'resultat', 'erreurs', 'correction', 'exemple'];
function proc(o) {
  const out = [h3(o.nom)];
  const st = { V: ['✔ VÉRIFIÉ', C.green], P: ['◐ PARTIELLEMENT VÉRIFIÉ', C.orange], N: ['✎ NON DOCUMENTÉ PUBLIQUEMENT', C.red] }[o.statut || 'V'];
  out.push(new Paragraph({ keepNext: true, spacing: { before: 0, after: 80 }, children: [new TextRun({ text: 'Statut de fiabilité : ', font: FONT, size: 20, color: C.text }), new TextRun({ text: st[0], font: SYM, size: 19, bold: true, color: st[1] }),
    ...(o.source ? [new TextRun({ text: '   Source : ', font: FONT, size: 20 }), ...rich(o.source, { size: 20 })] : [])] }));
  const rows = PKEY.map((k, i) => [`**${i + 2}. ${PROC[i]}**`, o[k] ?? 'Sans objet pour cette opération.']);
  out.push(...table(['1. Opération', o.nom], rows, [26, 74], { size: 19 }));
  return out;
}
function pngSize(f) { const b = fs.readFileSync(f); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; }
let figN = 0;
function fig(file, title, caption, o = {}) {
  const f = path.join(IMG, file); const { w, h } = pngSize(f); const maxW = o.maxW || 640; const maxH = o.maxH || 560;
  let ww = Math.min(maxW, o.natural ? w : maxW), hh = ww * h / w; if (hh > maxH) { hh = maxH; ww = hh * w / h; }
  figN++;
  return [new Paragraph({ keepNext: true, spacing: { before: 160, after: 60 }, children: [new TextRun({ text: `Figure ${figN} — ${title}`, font: FONT, size: 21, bold: true, color: C.navy })] }),
    new Paragraph({ keepNext: true, alignment: AlignmentType.CENTER, spacing: { before: 0, after: 60 }, children: [new ImageRun({ type: 'png', data: fs.readFileSync(f), transformation: { width: Math.round(ww), height: Math.round(hh) }, altText: { title, description: caption || title, name: file } })] }),
    new Paragraph({ spacing: { before: 0, after: 160 }, children: rich(caption || '', { size: 19, italics: true, color: '4A5568' }) })];
}
function legend(items) { return table(['N°', 'Élément repéré', 'Ce qu’il faut en faire'], items.map((r, i) => [`**${i + 1}**`, r[0], r[1]]), [7, 30, 63]); }

function cover(m) {
  const band = (t, size, color, bold, after = 120) => new Paragraph({ alignment: AlignmentType.LEFT, spacing: { before: 0, after }, children: [new TextRun({ text: t, font: FONT, size, color, bold })] });
  const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  return [sp(1400),
    new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], rows: [new TableRow({ children: [new TableCell({ width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: C.navy, color: 'auto' },
      borders: { top: none, bottom: none, left: none, right: none }, margins: { top: 500, bottom: 500, left: 500, right: 400 },
      children: [band(m.surtitre, 26, 'BFD3F2', true, 200), band(m.numero || '', 44, 'FFFFFF', true, 100), band(m.titre, 60, 'FFFFFF', true, 240), band(m.sousTitre, 28, 'DCEBFA', false, 0)] })] })] }),
    sp(500), ...(m.resume ? [p(m.resume, { size: 24 })] : []), sp(300),
    ...table(['Repère', 'Valeur'], m.meta, [30, 70], { size: 21 }),
    ...(m.note ? box('info', null, m.note) : []), br()];
}
function sommaire(pages = {}) {
  const out = [new Paragraph({ spacing: { before: 0, after: 200 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.blue, space: 4 } }, children: [new TextRun({ text: 'Sommaire', font: FONT, size: 36, bold: true, color: C.navy })] })];
  for (const h of heads.filter(h => h.level <= 2)) {
    out.push(new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: W, leader: 'dot' }], indent: { left: h.level === 2 ? 360 : 0 }, spacing: { before: h.level === 1 ? 90 : 0, after: 0 },
      children: [new InternalHyperlink({ anchor: h.id, children: [new TextRun({ text: h.text, font: FONT, size: h.level === 1 ? 21 : 19, bold: h.level === 1, color: h.level === 1 ? C.navy : C.text })] }),
        new TextRun({ text: '\t' + (pages[h.text] ?? ''), font: FONT, size: 20, color: C.text })] }));
  }
  return out;
}
function makeDoc(m, coverKids, tocKids, bodyKids) {
  const hs = (size, before, after, color) => ({ run: { font: FONT, size, bold: true, color }, paragraph: { spacing: { before, after }, keepNext: true, keepLines: true } });
  const pageProps = { page: { size: { width: 11906, height: 16838 }, margin: { top: 1300, bottom: 1200, left: 1134, right: 1134, header: 500, footer: 500 } } };
  const header = new Header({ children: [new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: W }], border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: C.blue, space: 4 } },
    children: [new TextRun({ text: m.enTete, font: FONT, size: 17, bold: true, color: C.navy }), new TextRun({ text: '\tGuide pratique professionnel – Comptabilité en gestion locative', font: FONT, size: 17, color: '5A6675' })] })] });
  const footer = new Footer({ children: [new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: W }], border: { top: { style: BorderStyle.SINGLE, size: 4, color: C.mid, space: 4 } },
    children: [new TextRun({ text: `Dernière mise à jour : ${m.maj} — Support de formation à usage interne, données fictives`, font: FONT, size: 16, color: '5A6675' }),
      new TextRun({ children: ['\tPage ', PageNumber.CURRENT, ' / ', PageNumber.TOTAL_PAGES], font: FONT, size: 17, color: C.navy, bold: true })] })] });
  return new Document({ creator: 'Manuel de formation', title: m.titreDoc, description: m.titreDoc,
    styles: { default: { document: { run: { font: FONT, size: 22, color: C.text } }, heading1: hs(34, 120, 220, C.navy), heading2: hs(27, 300, 120, C.blue), heading3: hs(23, 240, 80, C.navy) } },
    numbering: { config: [
      { reference: 'bul', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 400, hanging: 220 } } } }] },
      { reference: 'num', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 440, hanging: 320 } }, run: { bold: true, color: C.navy } } }] }] },
    sections: [{ properties: { ...pageProps, titlePage: true }, headers: { default: header, first: new Header({ children: [new Paragraph({ children: [] })] }) }, footers: { default: footer, first: new Footer({ children: [new Paragraph({ children: [] })] }) },
      children: [...coverKids, ...tocKids, ...bodyKids] }] });
}
// Génération en deux passes : la 2e renseigne les numéros de page du sommaire à partir du PDF de la 1re.
async function build(m, coverFn, bodyFn, outBase) {
  const out = path.join(__dirname, '..', 'livrables'); const docx = path.join(out, outBase + '.docx'), pdf = path.join(out, outBase + '.pdf');
  const once = async pages => { heads.length = 0; bmId = 0; listInstance = 0; figN = 0; const body = bodyFn(); const doc = makeDoc(m, coverFn(), m.sansSommaire ? [] : [...sommaire(pages), br()], body);
    fs.writeFileSync(docx, await Packer.toBuffer(doc)); execFileSync('soffice', ['--headless', '--convert-to', 'pdf', '--outdir', out, docx], { stdio: 'ignore' }); };
  await once({});
  const n = parseInt(execFileSync('pdfinfo', [pdf]).toString().match(/Pages:\s+(\d+)/)[1]); const pages = {}; const norm = s => s.replace(/\s+/g, ' ').trim();
  for (let i = 1; i <= n; i++) { const t = norm(execFileSync('pdftotext', ['-f', i, '-l', i, '-layout', pdf, '-']).toString());
    if (/\.{12,}/.test(t) && i <= 4) continue;
    for (const h of heads) if (!(h.text in pages) && t.includes(norm(h.text))) pages[h.text] = i; }
  await once(pages);
  try { execFileSync('zip', ['-d', docx, '*/'], { stdio: 'ignore' }); } catch (e) { }
  console.log(outBase, 'pages:', n, 'titres:', heads.length, 'sans page:', heads.filter(h => h.level <= 2 && !(h.text in pages)).map(h => h.text));
}
module.exports = { C, W, p, h1, h2, h3, bul, num, check, br, sp, box, table, proc, fig, legend, cover, build, rich };
