// Manuel complet – pages d'ouverture et index. Appelé par outils/manuel.py : node outils/manuel.js ouverture|index
const fs = require('fs'), path = require('path');
const { p, h1, h2, bul, box, table, cover, build } = require('./lib');
const D = JSON.parse(fs.readFileSync(path.join(__dirname, 'manuel_data.json'), 'utf8'));
const MAJ = '12 décembre 2026';
const ouverture = () => [
  h1('Sommaire général', { breakBefore: false }),
  ...table(['Partie', 'Contenu', 'Page'], D.parties.map(x => [`**${x.titre}**`, x.resume, String(x.debut)]), [30, 60, 10]),
  p(`Les numéros renvoient à la pagination du manuel complet, portée au bas de chaque page (« Manuel complet – page … / ${D.total} »). Chaque fiche conserve en outre son propre sommaire détaillé et sa pagination interne.`, { size: 19 }),
  h1('Introduction'),
  h2('À qui s’adresse ce manuel'),
  p('Ce manuel accompagne la prise de poste d’un gestionnaire comptable en gestion locative travaillant avec La Solution Crypto (version 6.2.10, module Gérance ; migration prévue vers la 6.4), dans une agence gérant des baux d’habitation et des baux commerciaux à Houilles, Carrières-sur-Seine, Sartrouville et Chatou.'),
  p('Chaque fiche répond aux mêmes questions : comment faire, pourquoi, quand, avec quels documents, quels calculs, quelles règles, quels contrôles, quelles conséquences en cas d’erreur et comment corriger.'),
  h2('Comment l’utiliser'),
  ...bul(['**Pour apprendre** : lire les fiches dans l’ordre 02, 03, 07, puis 01, 04, 05, 06, 08 ; faire les cas pratiques et les exercices avant de lire les corrigés.', '**Au quotidien** : garder les annexes à portée de main (formulaire, délais, checklists, arbres de décision).',
    '**En cas de doute sur un mot** : fiche 09, puis l’index en fin de manuel.', '**Pour calculer** : le classeur Excel fourni à part (16 onglets) applique les formules de la fiche 06.']),
  h2('Les repères de couleur'),
  ...table(['Repère', 'Signification'], [{ fill: 'B', cells: ['Bleu clair – « Information »', 'Explication, définition, rappel.'] }, { fill: 'V', cells: ['Vert – « Autorisé », « Vérifié »', 'Pratique admise ; information confirmée par une source officielle.'] },
    { fill: 'R', cells: ['Rouge – « Interdit »', 'Pratique prohibée ou erreur grave.'] }, { fill: 'O', cells: ['Orange – « Vigilance », « Sous conditions »', 'Point à contrôler ; règle soumise à conditions.'] }, ['Gris – tableaux et documents fictifs', 'Exemples pédagogiques, toujours signalés comme fictifs.']], [38, 62]),
  p('Chaque couleur est doublée d’un libellé écrit : le manuel reste lisible en noir et blanc.', { size: 19 }),
  h2('Ce que ce manuel garantit, et ses limites'),
  ...box('verif', 'Fiabilité', ['Les règles de droit viennent de sources officielles consultées les 11 et 12 décembre 2026 (Service-Public, ANIL, INSEE, impots.gouv.fr, Visale) ; chaque fiche cite ses sources et la date de vérification.', 'Les procédures du logiciel reprennent les libellés de l’aide officielle de l’éditeur (aide.crypto.fr). Aucun menu, bouton ou automatisme n’a été supposé.',
    'Les captures d’écran du logiciel sont des captures officielles de l’éditeur. Tous les autres documents sont des **exemples pédagogiques fictifs**, signalés comme tels.']),
  ...box('warn', 'Limites à connaître', ['Légifrance n’a pas pu être consulté par automate : les numéros d’articles sont cités d’après Service-Public et l’ANIL, et signalés quand ils n’ont pas été relus.', 'Le plan comptable, les journaux, les codes, les droits utilisateurs et les procédures internes de votre agence ne sont pas connus : les écritures sont des schémas de principe.',
    'Chaque fiche se termine par la liste de ses points non vérifiés ou à faire valider par votre responsable.', 'Ce manuel est un support de formation : il ne remplace ni les textes, ni le mandat, ni le bail, ni l’avis d’un juriste ou de votre responsable.']),
  ...box('ask', 'Confidentialité', 'Avant de transmettre une capture d’écran ou un document de l’agence pour compléter ce manuel, vérifiez que votre employeur l’autorise et masquez : noms, adresses, téléphones, courriels, RIB et IBAN, identifiants, numéros de dossiers, signatures, informations fiscales.'),
  h2('Tenir le manuel à jour'),
  p('Les indices, plafonds, seuils et barèmes changent chaque année ou chaque trimestre : la liste des informations à actualiser et des sites où les trouver figure en annexe L. Les chemins du logiciel sont à revoir après la migration vers la version 6.4.'),
];
const index = () => [
  h1('Index alphabétique', { breakBefore: false }),
  p('Pour chaque terme : la page du manuel complet où il est défini (fiche 09), puis les fiches où il est le plus employé. « An. » désigne les annexes.', { size: 19 }),
  ...table(['Terme', 'Définition, page', 'Fiches où le terme est traité'], D.index.map(r => [`**${r[0]}**`, r[1] ? String(r[1]) : '—', r[2] || '—']), [40, 20, 40], { size: 18 }),
];
const quoi = process.argv[2];
if (quoi === 'ouverture') build({ sansSommaire: true, enTete: 'Manuel complet', maj: MAJ, titreDoc: 'Guide pratique professionnel – Comptabilité en gestion locative' },
  () => cover({ surtitre: 'MANUEL DE FORMATION ET DE RÉFÉRENCE', numero: '', titre: 'Guide pratique professionnel – Comptabilité en gestion locative', sousTitre: 'Formation professionnelle – La Solution Crypto (Immobilier)',
    resume: 'Neuf fiches, douze annexes et un index pour apprendre, appliquer et contrôler la comptabilité de la gestion locative.',
    meta: [['Date d’édition', MAJ], ['Logiciel', 'La Solution Crypto 6.2.10, module Gérance (éditeur : Crypto)'], ['Périmètre', 'Baux d’habitation et commerciaux – Houilles, Carrières-sur-Seine, Sartrouville, Chatou'], ['Volume', `${D.total} pages`]],
    note: 'Support de formation à usage interne. Exemples et documents fictifs ; aucune donnée personnelle réelle.' }), ouverture, 'Manuel_Ouverture').catch(e => { console.error(e); process.exit(1); });
else build({ sansSommaire: true, enTete: 'Manuel complet – Index', maj: MAJ, titreDoc: 'Index alphabétique' }, () => [], index, 'Manuel_Index').catch(e => { console.error(e); process.exit(1); });
