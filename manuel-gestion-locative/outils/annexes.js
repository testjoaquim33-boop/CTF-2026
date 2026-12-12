// Annexes – Mémos, calendrier, modèles, checklists, arbres de décision. Lancer : node outils/annexes.js
// Les tableaux déjà validés dans les fiches sont repris directement depuis leur fichier source (aucune ressaisie).
const fs = require('fs'), path = require('path');
const { p, h1, h2, h3, bul, check, box, table, fig, br, cover, build } = require('./lib');
const MAJ = '12 décembre 2026';
const sp = n => `[[Service-Public ${n}|https://www.service-public.gouv.fr/particuliers/vosdroits/${n}]]`;
function ext(fichier, debut, fin, o = {}) {
  const src = fs.readFileSync(path.join(__dirname, fichier), 'utf8');
  let k = src.indexOf('const body = () => ['); if (k < 0) k = src.indexOf('module.exports = () => [');
  const head = src.slice(0, k);
  let a = src.indexOf(debut); if (a < 0) throw new Error('début introuvable : ' + fichier + ' / ' + debut);
  if (o.apres) a = src.indexOf('\n', a) + 1;
  const b = src.indexOf(fin, a + 1); if (b < 0) throw new Error('fin introuvable : ' + fichier + ' / ' + fin);
  return new Function('require', head + '\nreturn [' + src.slice(a, b) + '];')(require);
}
const modele = new Function('require', (s => s.slice(0, s.indexOf('const body = () => [')))(fs.readFileSync(path.join(__dirname, 'fiche08.js'), 'utf8')) + '\nreturn modele;')(require);
const VAL = 'Responsable, avant le premier envoi.';
const arbre = (f, t, src, maxH = 520) => fig(f, t, 'Schéma réalisé pour la formation. Détails : ' + src + '.', { maxH });

const body = () => [
  h1('Mode d’emploi des annexes', { breakBefore: false }),
  ...bul(['Chaque annexe commence sur une nouvelle page : elle peut être **imprimée seule**.', 'Les tableaux de synthèse sont ceux des fiches, repris à l’identique : en cas de mise à jour d’une fiche, ce document est régénéré.',
    'Les règles, leurs sources et leurs dates de vérification figurent dans les fiches citées.', 'Tous les exemples et modèles sont fictifs ; les modèles de courriers sont des propositions de formation à faire valider.']),
  ...table(['Annexe', 'Contenu', 'Fiche d’origine'], [['A', 'Formulaire de toutes les formules', '06'], ['B', 'Mémo des délais légaux', '03'], ['C', 'Tableau comparatif des baux', '02'], ['D', 'Mémo des charges récupérables et des réparations locatives', '03, 06'],
    ['E', 'Mémo des retenues sur dépôt de garantie', '04'], ['F', 'Mémo des honoraires', '05'], ['G', 'Calendrier annuel et planning des tâches', '07'], ['H', 'Guide rapide des procédures Crypto vérifiées', '01'],
    ['I', 'Modèles de courriers et de courriels', '08'], ['J', 'Checklists imprimables', 'Toutes'], ['K', 'Les onze arbres de décision', 'Toutes'], ['L', 'Liens officiels et informations à actualiser', '03']], [10, 66, 24]),

  h1('Annexe A – Formulaire de toutes les formules'),
  ...ext('fiche06.js', "...table(['Calcul', 'Formule', 'Excel", "h2('11.1"),
  ...box('info', 'Règles d’arrondi', ['Arrondir au centime, à la fin du calcul et non à chaque étape.', 'HT × 1,20 = TTC ; TTC ÷ 1,20 = HT.', 'Les mêmes formules sont programmées dans le classeur Excel (16 onglets).']),

  h1('Annexe B – Mémo des délais légaux'),
  ...ext('fiche03.js', "...table(['Délai', 'Durée'", "h1('9. Cas pratiques')"),
  p('Articles cités d’après Service-Public et l’ANIL ; ils n’ont pas été relus sur Légifrance (site inaccessible par automate). Délais des garants et de la CAF : fiche 08.', { size: 19 }),

  h1('Annexe C – Tableau comparatif des baux'),
  ...ext('fiche02.js', "...table(['Bail', 'Durée', 'Dépôt maximal'", "h1('6. Cas pratiques')"),

  h1('Annexe D – Mémo des charges récupérables'),
  h2('D.1 Charges récupérables (bail d’habitation, vide ou meublé)'),
  ...table(['Rubrique', 'Postes récupérables cités par Service-Public'], [
    { fill: 'V', cells: ['**Ascenseurs et monte-charge**', 'Électricité ; exploitation (visites périodiques, nettoyage, examen semestriel des câbles) ; petit matériel d’entretien ; menues réparations de la cabine, des paliers et des fusibles.'] },
    { fill: 'V', cells: ['**Eau froide, eau chaude, chauffage collectif**', 'Eau des occupants ; eau d’entretien des parties communes et des espaces extérieurs ; produits de traitement de l’eau ; énergie ; exploitation des compteurs généraux et individuels ; réparation des fuites sur joints.'] },
    { fill: 'V', cells: ['**Installations individuelles**', 'Chauffage et production d’eau chaude ; distribution d’eau dans les parties privatives (contrôle des raccordements, réglages, dépannage, joints des chasses d’eau).'] },
    { fill: 'V', cells: ['**Parties communes intérieures**', 'Électricité ; produits d’entretien, de désinsectisation et de désinfection ; entretien de la minuterie, des tapis, des vide-ordures ; réparation des appareils d’entretien ; frais de personnel d’entretien.'] },
    { fill: 'V', cells: ['**Espaces extérieurs**', 'Voies de circulation ; aires de stationnement ; abords des espaces verts ; équipements de jeux pour enfants.'] },
    { fill: 'V', cells: ['**Taxes et redevances**', 'Taxe ou redevance d’enlèvement des ordures ménagères ; taxe de balayage ; redevance d’assainissement.'] },
    { fill: 'O', cells: ['**Gardien, employé d’immeuble**', 'Sous conditions : gardien 75 % (entretien des parties communes **et** élimination des déchets) ou 40 % (une seule des deux tâches) ; employé d’immeuble 100 % (fiche 03).'] }], [30, 70], { size: 18 }),
  p(`Source : ${sp('F947')}, page vérifiée par l’administration le 15 avril 2025, lue le 12 décembre 2026 ; texte de référence : décret n° 87-713 du 26 août 1987 (annexe non relue sur Légifrance). La liste est **limitative**. Gardien : ${sp('F2122')}.`, { size: 19 }),
  h2('D.2 Charges non récupérables'),
  ...table(['Dépense', 'Pourquoi', 'Source'], [
    { fill: 'R', cells: ['Contrôle technique quinquennal de l’ascenseur', 'Exclu expressément', sp('F947')] },
    { fill: 'R', cells: ['Frais de gestion de la fiscalité locale ajoutés à la taxe d’ordures ménagères', 'Seule la taxe est récupérable', 'Fiche 03, § 5.5'] },
    { fill: 'R', cells: ['Honoraires de gestion, honoraires du syndic, assurance de l’immeuble, taxe foncière, gros travaux, remplacement d’équipements', 'Absents de la liste limitative', 'Déduction de la liste ; à confirmer au cas par cas'] },
    { fill: 'R', cells: ['Électricité du logement', 'Payée par le locataire avec son propre abonnement : ce n’est pas une charge à récupérer', sp('F947')] }], [46, 32, 22], { size: 18 }),
  h2('D.3 Les règles en six lignes'),
  ...table(['Règle', 'Contenu'], [['Provisions', 'Fixées d’après les résultats antérieurs et le budget prévisionnel ; justifiées.'], ['Régularisation', 'Au moins une fois par an : charges réelles − provisions.'], ['Un mois avant', 'Décompte par nature de charges, mode de répartition entre les logements, note sur le chauffage et l’eau chaude collectifs s’il y a lieu.'],
    ['Justificatifs', 'Tenus à disposition du locataire pendant 6 mois après l’envoi du décompte.'], ['Retard', 'Réclamation possible pendant 3 ans ; régularisation faite après la fin de l’année civile suivant l’exigibilité : paiement étalé sur 12 mois si le locataire le demande.'],
    ['Forfait', 'Meublé au forfait et bail mobilité : ni complément, ni régularisation.']], [22, 78], { size: 18, keep: true }),
  h2('D.4 Réparations locatives : qui entretient quoi'),
  ...table(['Zone', 'À la charge du locataire (exemples)', 'Reste au propriétaire (cité par la source)'], [
    ['Extérieur', 'Jardin privatif : tonte, taille, désherbage ; nettoyage des terrasses et auvents ; dégorgement des gouttières.', 'Façades et toitures végétalisées.'],
    ['Ouvertures', 'Graissage des gonds, petites réparations de poignées et de serrures, clés perdues, vitres détériorées, cordes et lames de stores.', 'Volets, si le locataire n’est pas responsable de la dégradation.'],
    ['Intérieur', 'Propreté des murs et plafonds, petits raccords de peinture, rebouchage des trous, entretien des sols, quelques lames de parquet, placards.', '—'],
    ['Plomberie, chauffage', 'Dégorgement, joints, colliers, flexibles, détartrage ; vidange de la fosse septique ; entretien annuel de la chaudière sauf clause contraire ; ramonage.', 'Canalisations vétustes ; curage de la fosse septique.'],
    ['Électricité, équipements', 'Ampoules, fusibles, interrupteurs, prises ; entretien des équipements cités au bail ; entretien et remplacement du détecteur de fumée.', 'Achat et pose du détecteur de fumée initial.']], [18, 50, 32], { size: 18 }),
  p(`Source : ${sp('F31697')}, page vérifiée le 21 mai 2025, lue le 12 décembre 2026 ; liste **non exhaustive** ; décret n° 87-712 du 26 août 1987. Selon l’article 7 d) de la loi du 6 juillet 1989 (non relu sur Légifrance), ces réparations ne sont pas dues par le locataire lorsqu’elles résultent de la vétusté, d’une malfaçon, d’un vice de construction, d’un cas fortuit ou de la force majeure.`, { size: 19 }),

  h1('Annexe E – Mémo des retenues sur dépôt de garantie'),
  ...box('warn', 'Avant toute retenue', 'Une différence entre les deux états des lieux ne suffit pas : il faut tenir compte de l’état initial, de la vétusté et d’un justificatif chiffré. Les durées de vie d’une grille de vétusté sont indicatives, jamais légales (fiche 04).'),
  ...ext('fiche04.js', "...table(['Nature de la retenue', 'Statut'", "h2('10.2"),

  h1('Annexe F – Mémo des honoraires'),
  ...ext('fiche05.js', "...table(['Prestation', 'Au propriétaire', 'Au locataire'", "h2('10.2"),

  h1('Annexe G – Calendrier annuel des tâches comptables'),
  ...table(['Mois', 'Échéances externes', 'Tâches du gestionnaire comptable'], [
    ['Janvier', 'Nouveaux plafonds d’honoraires de location (1ᵉʳ janvier) ; parution de l’IRL du 4ᵉ trimestre (mi-janvier)', 'Mettre à jour indices, plafonds et barèmes ; contrôles de fin d’année ; récapitulatifs annuels aux propriétaires.'],
    ['Février – mars', '31 mars : fin de la trêve hivernale', 'Préparer l’aide à la déclaration des revenus fonciers : vérifier les codes de nature des écritures ; point sur les dossiers contentieux.'],
    ['Avril – juin', 'Parution de l’IRL du 1ᵉʳ trimestre (mi-avril) ; période de déclaration des revenus des propriétaires', 'Envoyer les aides à la déclaration ; régularisations de charges après l’approbation des comptes des copropriétés ; appels trimestriels.'],
    ['Juillet – août', 'Parution de l’IRL du 2ᵉ trimestre (mi-juillet) ; 1ᵉʳ août : texte annuel sur l’évolution des loyers en zone tendue', 'Appels trimestriels ; départs et entrées d’été : décomptes de sortie et dépôts de garantie.'],
    ['Septembre – octobre', 'Avis de taxe foncière ; parution de l’IRL du 3ᵉ trimestre (mi-octobre)', 'Collecter les avis ; calculer et appeler la taxe d’ordures ménagères ; appels trimestriels.'],
    ['Novembre', '1ᵉʳ novembre : début de la trêve hivernale', 'Solder les régularisations de charges en retard ; relances d’impayés.'],
    ['Décembre', 'Clôture de l’exercice (selon l’agence)', 'Checklist de fin d’année ; justification de tous les soldes ; archivage.'],
    ['Chaque mois', 'Dates de révision des baux ; échéances des garants et de la CAF', 'Cycle mensuel : révisions, quittancement, encaissements, rapprochement, honoraires, reversements, comptes rendus de gestion.']], [16, 40, 44], { size: 18 }),
  p('Trame à adapter : les dates de parution des indices sont celles constatées en 2025 et 2026 (fiche 03) ; les dates de clôture, de reddition et de régularisation dépendent de l’agence, des mandats et des copropriétés. À faire annoter par votre responsable.', { size: 19 }),
  br(), h2('G.1 Planning quotidien, hebdomadaire, mensuel, annuel'),
  ...ext('fiche07.js', "...table(['Fréquence', 'Tâches', 'Renvoi']", "  p('Ce planning est une trame"),

  h1('Annexe H – Guide rapide des procédures Crypto vérifiées'),
  ...box('verif', 'Comment lire ce tableau', ['Les libellés de menus viennent de l’aide officielle aide.crypto.fr, lue le 11 décembre 2026 ; version de référence : 6.2.10, module Gérance. La colonne § renvoie à la fiche 01.', '✔ : procédure décrite par l’éditeur. ◐ : décrite en partie. ✎ : non documentée publiquement, à relever sur votre poste.']),
  ...ext('fiche01_b.js', "...table(['Opération', 'Où dans LSC", "h2('4.3 Consulter"),

  h1('Annexe I – Modèles de courriers et de courriels'),
  ...ext('fiche08.js', "...box('fic', 'Mode d’emploi des modèles'", "h1('8. Cas pratiques')").filter((x, i) => true),
  br(),
  h2('Autres modèles de gestion courante'),
  ...modele(10, 'Envoi du décompte de sortie et restitution du dépôt de garantie', 'Dans le délai légal après la remise des clés (fiche 04).', 'Votre départ du logement – décompte et dépôt de garantie',
    ['Madame, Monsieur,', 'Vous avez restitué les clés du logement situé [adresse] le [date].', 'Vous trouverez ci-joint le décompte de sortie. Dépôt de garantie versé : [montant]. Sommes retenues : [détail, montant et justificatif de chaque retenue]. Solde en votre faveur : [montant], viré ce jour sur le compte dont vous nous avez transmis le RIB.',
      '[Immeuble collectif : une provision de [montant] est conservée jusqu’à l’arrêté annuel des comptes de l’immeuble ; elle sera régularisée dans le mois qui suit leur approbation.]', 'Les justificatifs sont joints. Nous restons à votre disposition.'],
    'Joindre devis, factures, extraits des états des lieux. Aucune retenue forfaitaire.', VAL),
  ...modele(11, 'Envoi du décompte de régularisation des charges', 'Un mois avant la régularisation.', 'Régularisation de vos charges – période du [date] au [date]',
    ['Madame, Monsieur,', 'Vous trouverez ci-joint le décompte par nature des charges de votre logement pour la période citée, ainsi que le mode de répartition entre les logements.', 'Charges réelles : [montant]. Provisions versées : [montant]. Solde : [montant] [en votre faveur / à régler].',
      'Ce solde sera [porté sur votre avis d’échéance de … / remboursé par virement]. Votre provision mensuelle sera de [montant] à compter du [date].', 'Les pièces justificatives sont à votre disposition pendant six mois, sur rendez-vous.'],
    'Ne pas utiliser pour un bail au forfait.', VAL),
  ...modele(12, 'Information de révision du loyer', 'À la date de révision prévue au bail.', 'Révision annuelle de votre loyer',
    ['Madame, Monsieur,', 'Conformément à la clause de révision de votre bail, votre loyer est révisé à compter du [date].', 'Calcul : [loyer actuel] × [indice du trimestre de référence, valeur] ÷ [indice du même trimestre de l’année précédente, valeur] = [nouveau loyer] hors charges.', 'Vos provisions pour charges restent de [montant]. Indices publiés par l’INSEE.'],
    'Vérifier la clause, le trimestre et la classe énergétique (F ou G : pas de révision). Aucun rappel sur les mois passés.', VAL),
  ...modele(13, 'Envoi du compte rendu de gestion', 'Après chaque reversement.', 'Votre compte rendu de gestion – [période]',
    ['Madame, Monsieur,', 'Veuillez trouver ci-joint votre compte rendu de gestion pour la période du [date] au [date].', 'Le solde de [montant] a été viré le [date] sur votre compte.', '[Le cas échéant : information sur un impayé, un sinistre, des travaux.]'],
    'Vérifier le destinataire avant l’envoi : un compte rendu contient des données personnelles.', 'Procédure interne.'),
  ...modele(14, 'Demande d’avoir à un fournisseur', 'Facture ne correspondant pas au devis ou à la prestation.', 'Facture n° [numéro] du [date] – demande d’avoir',
    ['Madame, Monsieur,', 'Votre facture citée en objet, d’un montant de [montant], ne correspond pas [au devis accepté n° … de … / à la prestation réalisée] : [écart constaté].', 'Nous vous remercions de nous adresser un avoir et une facture rectifiée. Le règlement interviendra à réception.'],
    'Ne rien corriger à la main sur la facture.', 'Gestionnaire du lot.'),
  ...modele(15, 'Demande de coordonnées bancaires pour un remboursement', 'Avant tout remboursement.', 'Remboursement à votre profit – pièces à fournir',
    ['Madame, Monsieur,', 'Une somme de [montant] doit vous être remboursée au titre de [motif].', 'Merci de nous adresser un relevé d’identité bancaire à votre nom et de nous confirmer votre adresse postale.', 'Pour votre sécurité, nous pourrons vérifier ces coordonnées par téléphone avant le virement.'],
    'Ne jamais accepter le RIB d’un tiers sans accord écrit et validation.', 'Procédure interne.'),

  h1('Annexe J – Checklists imprimables'),
  h2('J.1 Travailler dans La Solution Crypto (fiche 01)'),
  ...ext('fiche01_b.js', "h3('Avant de commencer une session de travail')", "h1('9. À retenir"),
  br(), h2('J.2 Ouverture d’un dossier locataire (fiche 02)'),
  ...ext('fiche02.js', "...check(['J’ai lu le bail en entier", "...table(['Erreur', 'Conséquence', 'Correction']"),
  h2('J.3 Avant d’appliquer une règle (fiche 03)'),
  ...ext('fiche03.js', "...check(['J’ai identifié le type de bail", "...box('key', 'À retenir', ['Pas de mandat écrit"),
  h2('J.4 Avant de valider un calcul (fiche 06)'),
  ...ext('fiche06.js', "h2('11.1 Checklist avant de valider un calcul')", "...box('key'", { apres: true }),
  br(), h2('J.5 Avant chaque remboursement de dépôt de garantie (fiche 04)'),
  ...ext('fiche04.js', "h2('10.2 Checklist avant chaque remboursement')", "h2('10.3", { apres: true }),
  h2('J.6 Avant de valider une facturation d’honoraires (fiche 05)'),
  ...ext('fiche05.js', "h2('10.2 Checklist avant de valider", "...box('key'", { apres: true }),
  br(), h2('J.7 Suivi des impayés (fiche 08)'),
  ...ext('fiche08.js', "h2('11.1 Checklist de suivi des impayés')", "h2('11.2", { apres: true }),
  br(), h2('J.8 Fin de mois (fiche 07)'),
  ...ext('fiche07.js', "h2('9.2 Checklist de fin de mois')", "h2('9.3", { apres: true }),
  h2('J.9 Fin d’année (fiche 07)'),
  ...ext('fiche07.js', "h2('9.3 Checklist de fin d’année')", "...box('key'", { apres: true }),

  h1('Annexe K – Les onze arbres de décision'),
  ...arbre('f04_arbre.png', 'K.1 Puis-je effectuer cette retenue sur le dépôt de garantie ?', 'fiche 04'),
  ...arbre('ax_recup.png', 'K.2 Cette charge est-elle récupérable ?', 'annexe D, fiches 03 et 06'),
  br(),
  ...arbre('ax_reviser.png', 'K.3 Puis-je réviser ce loyer ?', 'fiches 03 et 06'),
  ...arbre('ax_indice.png', 'K.4 Quel indice dois-je utiliser ?', 'fiches 02 et 06'),
  br(),
  ...arbre('f02_arbre.png', 'K.5 Quel est le type de bail concerné ?', 'fiche 02'),
  ...arbre('f05_arbre.png', 'K.6 Puis-je facturer ces honoraires ?', 'fiche 05'),
  br(),
  ...arbre('ax_quipaie.png', 'K.7 Qui doit payer cette facture ?', 'annexe D, fiches 04 et 07'),
  ...arbre('ax_rembourser.png', 'K.8 Dois-je effectuer ce remboursement ?', 'fiches 04, 07 et 08'),
  br(),
  ...arbre('ax_reverser.png', 'K.9 Puis-je reverser cette somme au propriétaire ?', 'fiche 07'),
  ...arbre('f08_arbre.png', 'K.10 Comment traiter cet impayé ?', 'fiche 08'),
  br(),
  ...arbre('f07_arbre.png', 'K.11 Comment identifier et corriger une erreur comptable ?', 'fiche 07'),
  p('Ces arbres sont des aides à la décision : ils ne remplacent ni le bail, ni le mandat, ni la validation de votre responsable.', { size: 19 }),

  h1('Annexe L – Liens officiels et informations à actualiser'),
  h2('L.1 Informations à actualiser'),
  ...ext('fiche03.js', "h2('13.2 Informations à actualiser')", "h2('13.3", { apres: true }),
  h2('L.2 Sources officielles consultées le 11 décembre 2026'),
  ...ext('fiche03.js', "h2('13.3 Sources officielles", "  p('Cette fiche est un support de formation", { apres: true }),
  ...table(['Autres sources utilisées dans le manuel', 'Sujets'], [['[[aide.crypto.fr|https://aide.crypto.fr]]', 'La Solution Crypto : aide officielle de l’éditeur (fiche 01)'], ['[[anil.org|https://www.anil.org]]', 'Impayés, caution, aides au logement, modèles de lettres (fiche 08)'],
    ['[[visale.fr|https://www.visale.fr]]', 'Garantie Visale (fiche 08)'], ['[[impots.gouv.fr|https://www.impots.gouv.fr]]', 'Taxe d’ordures ménagères, revenus fonciers, TVA'], ['[[cnil.fr|https://www.cnil.fr]]', 'Données personnelles, durées de conservation (fiche 03)']], [40, 60]),
];

build({ enTete: 'Annexes – Mémos et outils pratiques', maj: MAJ, titreDoc: 'Annexes – Mémos, modèles, checklists et arbres de décision' },
  () => cover({ surtitre: 'GUIDE PRATIQUE PROFESSIONNEL – COMPTABILITÉ EN GESTION LOCATIVE', numero: 'ANNEXES', titre: 'Mémos et outils pratiques', sousTitre: 'Formulaire, délais, charges, retenues, honoraires, calendrier, modèles, checklists, arbres de décision',
    resume: 'Douze annexes imprimables séparément, à garder à portée de main : les synthèses des neuf fiches, un calendrier annuel, quinze modèles de courriers, neuf checklists et onze arbres de décision.',
    meta: [['Usage', 'Chaque annexe commence sur une nouvelle page'], ['Origine des tableaux', 'Repris à l’identique des fiches 01 à 08'], ['Dernière mise à jour', MAJ]],
    note: 'Les modèles de courriers sont des propositions de formation, non des modèles officiels. Les exemples sont fictifs.' }),
  body, 'Annexes_Memos-et-outils-pratiques').catch(e => { console.error(e); process.exit(1); });
