// Fiche 05 – La facturation des honoraires. Lancer : node outils/fiche05.js
const { p, h1, h2, h3, bul, num, check, box, table, fig, legend, br, cover, build } = require('./lib');
const MAJ = '12 décembre 2026';
const sp = n => `[[Service-Public ${n}|https://www.service-public.gouv.fr/particuliers/vosdroits/${n}]]`;
const ep = n => `[[Entreprendre.Service-Public ${n}|https://entreprendre.service-public.gouv.fr/vosdroits/${n}]]`;
const BOFIP = '[[BOFiP BOI-RFPI-BASE-20-10|https://bofip.impots.gouv.fr/bofip/5804-PGP.html/identifiant=BOI-RFPI-BASE-20-10-20160706]]';
const NV = '**Non vérifié**';
const R = ['Définition et prestation', 'Qui paie', 'Conditions de facturation', 'Facturation interdite', 'Base de calcul et taux', 'Plafond légal et zone', 'TVA, HT et TTC', 'Fréquence', 'Traitement comptable', 'À vérifier dans le mandat', 'Correction d’une erreur', 'Exemples chiffrés', 'Erreurs fréquentes'];
const hono = (titre, v) => [...(/^3\.(2|4|6|8|10|12|14) /.test(titre) ? [br()] : []), h2(titre), ...table(['Rubrique', 'Contenu'], R.map((r, i) => [r, v[i]]).filter(x => x[1] != null), [24, 76], { size: 18 })];
// Textes communs
const LIBRE = 'Aucun plafond légal trouvé dans les sources lues : prix du mandat, sans distinction de zone.';
const TVA = 'TVA de 20 % si l’agence y est assujettie : TTC = HT × 1,20 (§ 1.3).';
const CPTA = 'Débit du compte propriétaire, crédit d’un compte d’honoraires (dans LSC : journal HO, comptes 47xxx ; fiche 01, § 4.10).';
const CORR = 'Avant lettrage ou facturation : annulation du calcul. Après : avoir, puis nouvelle facture (§ 5.5).';
const PLAF = 'Part du locataire : au plus la moitié du prix TTC **et** au plus 12,10 / 10,09 / 8,07 € par m² selon la zone, pour l’ensemble visite + dossier + bail.';
const LOCINT = 'Toute somme au locataire au-delà du double plafond ; toute facturation avant la réalisation de la prestation.';

const body = () => [
  h1('0. Mode d’emploi de cette fiche', { breakBefore: false }),
  h2('0.1 Objectifs et compétences visées'),
  ...bul(['**distinguer** les honoraires de l’agence, les primes d’assurance et les frais refacturés ;', '**savoir** qui paie chaque prestation, et dans quelle limite ;', '**calculer** des honoraires proportionnels ou forfaitaires, en HT et en TTC ;',
    '**vérifier** dans le mandat la base, le taux et le fait générateur avant de facturer ;', '**contrôler** une facture et corriger une erreur par un avoir ;', '**retrouver** les paramètres d’honoraires dans La Solution Crypto.']),
  h2('0.2 Périmètre et fiabilité'),
  ...table(['Point', 'Ce que contient la fiche'], [
    ['Honoraires réglementés', `Honoraires de location d’un logement loué en résidence principale : règles lues sur ${sp('F375')} (vérifiée par l’administration le 12 janvier 2026) et sur l’ANIL.`],
    ['Honoraires libres', 'Gestion courante et prestations annexes : les sources officielles disent seulement qu’ils sont **fixés librement** et **précisés dans le mandat**. Les taux cités dans la fiche sont **fictifs** ; ce ne sont ni des tarifs de marché ni des tarifs conseillés.'],
    ['Bail commercial et professionnel', 'Les plafonds de la loi de 1989 ne s’y appliquent pas : la répartition des honoraires résulte du bail et du mandat (fiche 02).'],
    ['Logiciel', 'Paramètres et traitements décrits par l’aide officielle de Crypto, déjà détaillés en fiche 01, § 4.10. Rien d’autre n’est supposé.'],
    ['Ce qui n’a pas pu être lu', 'Légifrance refuse les consultations automatisées : les articles sont cités d’après Service-Public, l’ANIL et le BOFiP.']], [26, 74]),
  ...box('ask', 'Deux informations de votre agence me manquent toujours', ['Vos honoraires de gestion sont-ils calculés sur les sommes **encaissées** ou **quittancées**, et sur quelle assiette (loyer seul, loyer et charges) ?', 'Votre agence est-elle **assujettie à la TVA** (cas général) et vos mandats expriment-ils les taux en HT ou en TTC ?', 'La réponse se lit dans la clause « Rémunération » d’un mandat et sur une facture d’honoraires : inutile de me transmettre le document, les deux réponses suffisent.']),

  h1('1. Les notions de base'),
  h2('1.1 Trois natures de sommes à ne pas confondre'),
  ...table(['Nature', 'Définition', 'Bénéficiaire final', 'TVA', 'Exemples'], [
    { fill: 'B', cells: ['**Honoraires de l’agence**', 'Prix d’une prestation rendue par l’agence.', 'L’agence', 'Oui, sauf franchise en base', 'Gestion courante, mise en location, suivi de travaux'] },
    { fill: 'O', cells: ['**Primes d’assurance**', 'Prix d’un contrat d’assurance souscrit pour le compte du bailleur.', 'L’assureur', 'Régime propre aux assurances : ' + NV + ', lire l’appel de prime', 'Assurance loyers impayés, propriétaire non occupant'] },
    { fill: 'V', cells: ['**Frais refacturés (débours)**', 'Dépense payée par l’agence pour le compte du mandant, répercutée à l’identique.', 'Le tiers payé', 'Selon la facture du tiers', 'Commissaire de justice, diagnostics, timbres'] }], [18, 30, 14, 20, 18]),
  ...box('warn', 'Pourquoi la distinction compte', ['Une prime d’assurance n’est pas un produit de l’agence : elle se reverse à l’assureur.', 'Pour le bailleur au régime réel, « frais de gestion » et « primes d’assurance » sont deux rubriques distinctes de sa déclaration.', 'Si l’agence perçoit une commission sur l’assurance, sa nature et son traitement sont à faire préciser par votre responsable (' + NV + ').']),
  h2('1.2 Les bases de facturation'),
  ...table(['Notion', 'Définition', 'Exemple (loyer 820,00 € + charges 90,00 €)'], [
    ['Honoraires **forfaitaires**', 'Montant fixe, quelle que soit la somme gérée.', 'Vacation de 60,00 € HT'],
    ['Honoraires **proportionnels**', 'Pourcentage appliqué à une base (l’assiette).', '7 % de la base'],
    ['Base **loyer hors charges**', 'Seul le loyer entre dans l’assiette.', '820,00 × 7 % = 57,40 € HT'],
    ['Base **loyer charges comprises**', 'Loyer + provisions (et accessoires selon le mandat).', '910,00 × 7 % = 63,70 € HT'],
    ['Base **encaissée**', 'Sommes réellement reçues sur la période. Pas d’encaissement, pas d’honoraires.', 'Le locataire ne paie que 600,00 € : 600,00 × 7 % = 42,00 € HT'],
    ['Base **quittancée**', 'Sommes appelées, payées ou non.', '910,00 × 7 % = 63,70 € HT, même en cas d’impayé'],
    ['Taux exprimé **HT**', 'La TVA s’ajoute.', '7 % HT = 8,40 % TTC'],
    ['Taux exprimé **TTC**', 'La TVA est comprise.', '8,40 % TTC = 7 % HT'],
    ['Honoraires **réglementés**', 'Un texte plafonne le prix ou désigne le payeur.', 'Part du locataire à la mise en location'],
    ['Honoraires **libres**', 'Fixés par le mandat, dans le respect de l’affichage des prix.', 'Gestion courante']], [26, 40, 34]),
  ...box('info', 'Dans La Solution Crypto', 'L’aide officielle indique que les honoraires de gestion sont calculés **sur les encaissements**, avec un taux et une assiette par défaut repris sur les mandats ; les honoraires « 2 » et « 3 » (assurance loyers impayés, vacance) peuvent être calculés **sur le quittancement** (option). C’est le mandat qui fait foi : le paramétrage doit le refléter.'),
  h2('1.3 HT, TVA, TTC'),
  ...fig('f05_ttc.png', 'Passer du HT au TTC et inversement', 'Exemple : honoraires de gestion de 7 % HT sur 910,00 € encaissés. Schéma réalisé pour la formation.', { maxH: 300 }),
  ...table(['Point', 'Règle', 'Source'], [['Taux', 'Taux normal de **20 %** en métropole. Aucune page lue ne prévoit de taux particulier pour les honoraires de gestion.', 'BOFiP BOI-TVA-LIQ-20 ; CGI, art. 278'],
    ['Plafonds de location', 'Exprimés **TTC**.', sp('F375')], ['Franchise en base', 'Prestataire de services dont le chiffre d’affaires de l’année précédente ne dépasse pas 37 500 € (tolérance 41 250 €) : pas de TVA facturée. Peu probable pour une agence de gestion.', ep('F21746')]], [22, 56, 22]),
  h2('1.4 Le cadre : mandat, affichage, facture'),
  ...table(['Obligation', 'Contenu', 'Nature'], [
    { fill: 'V', cells: ['Mandat écrit', 'Il précise la mission, l’étendue des pouvoirs, **les conditions de rémunération et la partie qui la supporte**, la durée, le numéro d’inscription au registre des mandats.', 'Obligatoire (loi Hoguet ; fiche 03)'] },
    { fill: 'V', cells: ['Affichage des prix', 'Prix maximum TTC de chaque prestation et indication de qui la paie : à l’entrée de l’agence, en vitrine, sur les sites d’annonces. Si le prix dépend du loyer, les éléments de calcul sont affichés.', 'Obligatoire (arrêté du 10 janvier 2017)'] },
    { fill: 'V', cells: ['Mention au bail', 'Le bail d’habitation reproduit les règles de l’article 5 et les plafonds applicables.', 'Obligatoire'] },
    { fill: 'R', cells: ['Sommes exigibles du locataire à la signature', 'Uniquement le loyer, le dépôt de garantie et sa part des frais de mise en location.', 'Tout le reste est interdit'] },
    { fill: 'R', cells: ['Quittance', 'Gratuite. Aucun frais d’envoi, de relance ni de pénalité à la charge du locataire.', 'Interdit'] }], [24, 54, 22]),
  p(`Sources : ${sp('F375')}, ${sp('F31269')}, ${sp('F2889')} ; ANIL.`, { size: 19 }),
  ...fig('f05_mandat.png', 'Extrait annoté d’une clause de rémunération', 'Exemple pédagogique – Document fictif. Les taux sont inventés.', { maxH: 310 }),
  ...legend([['Numéro de mandat', 'Il renvoie au registre des mandats : pas de mandat, pas d’honoraires.'], ['Taux et mention HT', 'Le taux est-il HT ou TTC ? La TVA s’ajoute-t-elle ?'], ['Assiette', '« Encaissées » ou « quittancées » ; loyers seuls ou loyers, charges et accessoires.'], ['Fait générateur et fréquence', 'Quand les honoraires sont-ils prélevés ?'],
    ['Barème annexé', 'Les honoraires de location renvoient au barème affiché, borné par la loi pour le locataire.'], ['Seuil et base des honoraires sur travaux', 'Montant HT ou TTC des travaux ? À partir de quel seuil ?'], ['Assurance', 'Prime distincte des honoraires : elle est reversée à l’assureur.']]),

  h1('2. Les honoraires de mise en location'),
  ...fig('f05_partage.png', 'Répartition entre le bailleur et le locataire', 'Bail d’habitation en résidence principale, vide ou meublé. Schéma réalisé pour la formation.', { maxH: 400 }),
  ...fig('f05_plafonds.png', 'Plafonds 2026 et situation de vos quatre communes', 'Zonage relevé le 11 décembre 2026 (fiche 03, § 8). Le simulateur de Service-Public tranche pour une adresse donnée.', { maxH: 360 }),
  ...box('warn', 'Houilles et Carrières-sur-Seine', 'Deux fichiers ministériels se contredisent (zone très tendue selon le zonage de juin 2026, zone tendue selon un fichier de 2015). Avant de paramétrer 12,10 €, vérifiez l’adresse dans le simulateur « Frais d’agence immobilière : estimer la part du locataire » de Service-Public et faites valider par votre responsable. Dans le doute, 10,09 € ne lèse jamais le locataire.'),
  h2('2.1 La méthode de calcul, pas à pas'),
  ...num(['Relever la **surface habitable** au bail et la **zone** de la commune.', 'Calculer les deux plafonds au m² : surface × plafond « visite, dossier, bail » ; surface × 3,03 € pour l’état des lieux d’entrée.', 'Pour chaque groupe, prendre **la moitié du prix TTC** facturé par l’agence.',
    'Part du locataire = le plus petit des deux montants, groupe par groupe.', 'Part du bailleur = prix total − part du locataire, plus les prestations qui lui incombent seul (entremise, négociation, annonces).']),
  p('Excel : `=MIN(prix_TTC/2;surface*plafond)` – onglet « Honoraires » du classeur.', { size: 19 }),
  ...table(['Dossier', 'Données', 'Calcul', 'Locataire', 'Bailleur'], [
    ['A – T2 de 46 m², Sartrouville (zone tendue)', 'Visite, dossier, bail : 900,00 € TTC. État des lieux : 240,00 € TTC.', 'Plafonds : 46 × 10,09 = 464,14 ; 46 × 3,03 = 139,38. Moitiés : 450,00 et 120,00.', '450,00 + 120,00 = **570,00 €**', '**570,00 €**'],
    ['B – Studio de 22 m², Chatou (zone très tendue)', 'Visite, dossier, bail : 800,00 € TTC. État des lieux : 200,00 € TTC.', 'Plafonds : 22 × 12,10 = 266,20 ; 22 × 3,03 = 66,66. Moitiés : 400,00 et 100,00.', '266,20 + 66,66 = **332,86 €**', '1 000,00 − 332,86 = **667,14 €**'],
    ['C – T4 de 95 m², Sartrouville', 'Visite, dossier, bail : 1 200,00 € TTC. Pas d’état des lieux par l’agence.', 'Plafond : 95 × 10,09 = 958,55. Moitié : 600,00.', '**600,00 €**', '**600,00 €**']], [22, 24, 26, 14, 14]),
  ...box('info', 'Lecture', 'Dossier A : c’est la règle de la moitié qui limite. Dossier B : c’est le plafond au m². Le logiciel applique la même logique : l’aide de Crypto indique que LSC réduit la part du locataire si elle dépasse celle du propriétaire (fiche 01, § 4.10).'),
  ...fig('f05_facture.png', 'Facture d’honoraires de location, annotée', 'Exemple pédagogique – Document fictif.', { maxH: 330 }),
  ...legend([['Numéro', 'Unique, dans une suite chronologique continue.'], ['Identité de l’agence', 'Dénomination, Siren, adresse, forme et capital, numéro de TVA.'], ['Carte professionnelle', 'Numéro et lieu de délivrance figurent sur les documents de l’agence (fiche 03).'], ['Client', 'Nom et adresse du débiteur de cette facture.'],
    ['Dates', 'Émission et réalisation de la prestation : pas de facturation avant la signature du bail ou l’état des lieux.'], ['Ventilation', 'Bonne pratique : faire apparaître le prix total et la part de chacun, pour prouver le respect de la moitié.'], ['HT et TVA', '570,00 ÷ 1,20 = 475,00 ; TVA 95,00.'], ['Rappel des plafonds', 'Le locataire peut vérifier seul : 450,00 ≤ 464,14 et 120,00 ≤ 139,38.']]),

  h1('3. Les quinze types d’honoraires'),
  p('Une fiche par type, sur la même grille. Lorsqu’une rubrique renvoie au mandat, c’est qu’aucune règle légale n’a été trouvée dans les sources officielles lues : seul votre mandat répond.'),
  ...hono('3.1 Honoraires de gestion courante', [
    'Rémunération de l’administration du bien : appel et encaissement des loyers, quittances, révision, régularisation des charges, paiement des factures, reddition des comptes.',
    'Le **propriétaire** à 100 %. Rien au locataire.', 'Mandat de gestion écrit en cours ; fait générateur prévu au mandat (encaissement ou quittancement).', 'Au locataire, sous quelque nom que ce soit (frais de gestion, de quittance, d’avis d’échéance).',
    'Pourcentage du mandat appliqué à l’assiette du mandat. Exemple fictif : 7 % HT des sommes encaissées.', LIBRE, TVA, 'À chaque reddition de comptes (mensuelle ou trimestrielle selon le mandat).', CPTA + ' Les honoraires viennent en déduction du solde reversé au propriétaire.',
    ['Taux ; HT ou TTC.', 'Assiette : loyer seul ou loyer, charges et accessoires ; encaissé ou quittancé.', 'Sort des indemnités d’assurance, du dépôt de garantie conservé, des régularisations.', 'Minimum de perception éventuel.'], CORR,
    ['910,00 € encaissés × 7 % = 63,70 € HT ; TVA 12,74 € ; **76,44 € TTC**.', 'Encaissement partiel de 600,00 € : 42,00 € HT ; TVA 8,40 € ; **50,40 € TTC**.', 'Trimestre de 2 730,00 € encaissés : 191,10 € HT ; **229,32 € TTC**.'],
    ['Calculer sur le quittancé alors que le mandat dit « encaissé ».', 'Appliquer le taux par défaut du logiciel au lieu de celui du mandat.', 'Prélever des honoraires sur le dépôt de garantie encaissé alors que le mandat ne le prévoit pas.']], false),
  ...hono('3.2 Honoraires de mise en location', [
    'Ensemble des prestations pour trouver un locataire et conclure le bail : entremise, négociation, visites, dossier, bail, état des lieux d’entrée.',
    'Bailleur et locataire. Le locataire ne participe qu’aux quatre prestations partageables (chapitre 2).', 'Bail signé ; prestations réalisées ; prix affiché.', LOCINT, 'Barème de l’agence (forfait, pourcentage du loyer annuel ou prix au m²).', PLAF + ' État des lieux d’entrée : 3,03 € par m².', TVA + ' Les plafonds s’entendent TTC.',
    'Une fois, à l’entrée du locataire.', 'Part bailleur : débit du compte propriétaire. Part locataire : appelée au locataire avec le premier loyer. Dans LSC : « Calcul d’honoraires location » (part propriétaire).', ['Barème annexé ; prestations comprises.', 'Qui réalise l’état des lieux.', 'Honoraires dus ou non si le propriétaire trouve lui-même le locataire.'],
    'Trop-perçu sur le locataire : remboursement et avoir, sans attendre une réclamation.', ['Dossiers A, B et C du § 2.1.'], ['Appliquer le plafond d’une autre zone.', 'Oublier la règle de la moitié.', 'Utiliser la surface « Carrez » ou la surface utile au lieu de la surface habitable.']]),
  ...hono('3.3 Honoraires de recherche de locataire', [
    'Annonces, diffusion, sélection des candidats, négociation : c’est l’« entremise ».', 'Le **bailleur** seul.', 'Mandat ; bail effectivement conclu si le mandat lie la rémunération au résultat.', 'Toute participation du locataire.', 'Selon le mandat.', LIBRE, TVA, 'Une fois, à la conclusion du bail.', CPTA,
    ['La recherche est-elle comprise dans le prix de mise en location ou facturée à part ?', 'Frais d’annonce : compris ou refacturés ?'], CORR, ['Forfait fictif de 300,00 € HT : TVA 60,00 € ; **360,00 € TTC**, au bailleur.'], ['Répartir ces frais par moitié avec le locataire.']]),
  ...hono('3.4 Honoraires de visite', [
    'Organisation et réalisation des visites du logement avec le candidat.', 'Partage bailleur / locataire.', 'Le locataire ne doit rien s’il ne signe pas de bail : seul le locataire entrant est redevable.', LOCINT + ' Aucun « droit de visite » ne peut être demandé à un candidat.',
    'Compris dans le groupe « visite, dossier, bail ».', PLAF, TVA, 'Une fois.', 'Comme la mise en location.', 'Le barème distingue-t-il la visite, ou forme-t-elle un prix global avec le dossier et le bail ?', CORR, ['Incluse dans les 900,00 € du dossier A.'], ['Facturer séparément visite, dossier et bail en appliquant trois fois le plafond : le plafond au m² couvre **les trois ensemble**.']]),
  ...hono('3.5 Honoraires de constitution du dossier', [
    'Collecte et contrôle des pièces du candidat, dans la limite de la liste des pièces autorisées.', 'Partage bailleur / locataire.', 'Bail signé.', LOCINT + ' Aucun « frais de dossier » à un candidat non retenu.', 'Compris dans le groupe « visite, dossier, bail ».', PLAF, TVA, 'Une fois.', 'Comme la mise en location.', 'Idem § 3.4.', CORR, ['Incluse dans les 900,00 € du dossier A.'], ['Facturer des frais de dossier en plus du plafond.']]),
  ...hono('3.6 Honoraires de rédaction du bail', [
    'Établissement du contrat conforme au bail type et de ses annexes.', 'Partage bailleur / locataire.', 'Bail signé.', LOCINT, 'Compris dans le groupe « visite, dossier, bail ».', PLAF, TVA, 'Une fois ; de nouveau en cas de renouvellement avec nouveau bail (§ 3.9).',
    'Comme la mise en location. LSC : paramètre « Honoraires location », lignes regroupées ou détaillées (mise en location, rédaction de bail, état des lieux).', 'Prix de la rédaction ; rédaction d’un **avenant** : règle ' + NV + ' dans les sources lues, donc à la charge du bailleur par prudence.', CORR,
    ['Bail seul facturé 300,00 € TTC pour 30 m² en zone tendue : moitié 150,00 ; plafond 302,70 ; **locataire 150,00 €**.'], ['Facturer au locataire la rédaction d’un avenant sans base vérifiée.']]),
  ...hono('3.7 Honoraires d’état des lieux d’entrée', [
    'Établissement contradictoire de l’état des lieux d’entrée par l’agence.', 'Partage bailleur / locataire.', 'État des lieux réalisé par un professionnel mandaté ; si les parties le font elles-mêmes, aucun honoraire.', 'Dépasser la part du bailleur ou 3,03 € par m².', 'Barème de l’agence.',
    'Part du locataire : au plus la moitié **et** au plus **3,03 € par m²** de surface habitable, quelle que soit la zone.', TVA, 'Une fois, à l’entrée.', 'Comme la mise en location.', 'Prix de l’état des lieux ; recours éventuel à un prestataire extérieur.', CORR,
    ['46 m² : plafond 139,38 € ; prestation à 240,00 € TTC : **locataire 120,00 €**.', '22 m² : plafond 66,66 € ; prestation à 200,00 € TTC : **locataire 66,66 €**, bailleur 133,34 €.'], ['Appliquer le plafond de zone (10,09 ou 12,10) à l’état des lieux.']]),
  ...hono('3.8 Honoraires d’état des lieux de sortie', [
    'Établissement de l’état des lieux de sortie.', 'Le **bailleur** seul.', 'Mandat.', '**Toute facturation au locataire** d’un état des lieux de sortie amiable ; la clause contraire est réputée non écrite.', 'Selon le mandat.',
    'Exception légale : constat par commissaire de justice quand une partie fait défaut ; frais partagés par moitié, au tarif réglementé (fiche 04).', TVA, 'Une fois, à la sortie.', CPTA, 'Compris dans les honoraires de gestion ou facturé à part au bailleur ?', 'Somme retenue à tort sur le dépôt de garantie : restitution immédiate (majoration de retard possible, fiche 04).',
    ['Prestation fictive de 150,00 € HT : **180,00 € TTC** au bailleur ; 0,00 € au locataire.'], ['Retenir des « honoraires d’état des lieux » sur le dépôt de garantie à la sortie.']]),
  ...hono('3.9 Honoraires de renouvellement de bail', [
    'Rédaction d’un **nouveau bail** lors du renouvellement.', 'Partage, si un nouveau bail est réellement nécessaire.', 'Un nouveau bail s’impose en cas de hausse d’un loyer sous-évalué ou de modification des conditions. Une **reconduction tacite** ne donne lieu à aucun acte.', 'Facturer une reconduction tacite au locataire.', 'Barème de l’agence.',
    'Mêmes plafonds que la rédaction du bail.', TVA, 'À chaque renouvellement avec nouveau bail.', 'Comme la mise en location.', 'Le mandat prévoit-il des honoraires de renouvellement à la charge du bailleur ?', CORR,
    ['Nouveau bail facturé 400,00 € TTC pour 46 m² en zone tendue : moitié 200,00 ; plafond 464,14 ; **locataire 200,00 €**.'], ['Confondre renouvellement et reconduction tacite.']]),
  ...hono('3.10 Honoraires de suivi de travaux', [
    'Demande de devis, commande, suivi et réception de travaux pour le compte du bailleur, au-delà de l’entretien courant.', 'Le **bailleur** seul.', 'Prévus au mandat ; accord du bailleur sur les travaux ; travaux réalisés.', 'Au locataire ; au bailleur si le mandat ne les prévoit pas.',
    'Selon le mandat : pourcentage du montant des travaux, souvent au-delà d’un seuil. Exemple fictif : 3 % HT du montant TTC des travaux au-delà de 1 500,00 €.', LIBRE, TVA, 'À la facturation des travaux.', CPTA,
    ['Assiette : montant HT ou TTC des travaux.', 'Seuil de déclenchement.', 'Travaux urgents : accord préalable requis ?'], CORR, ['Travaux de 4 800,00 € TTC × 3 % = 144,00 € HT ; TVA 28,80 € ; **172,80 € TTC**.', 'Travaux de 1 200,00 € TTC : sous le seuil, **0,00 €**.'], ['Calculer sur le HT quand le mandat dit TTC, ou l’inverse.', 'Facturer sur un simple devis.']]),
  ...hono('3.11 Honoraires de prestations complémentaires', [
    'Prestations hors gestion courante : représentation en assemblée générale, aide à la déclaration des revenus fonciers, vacations, clôture de compte.', 'Le **bailleur** seul.', 'Prévues au mandat ou acceptées par écrit ; prestation réalisée.', 'Au locataire. Au bailleur sans base contractuelle.',
    'Forfait ou vacation horaire, selon le mandat.', LIBRE, TVA, 'À la prestation ; souvent annuelle (aide à la déclaration).', CPTA + ' LSC : trois lignes d’« honoraires forfaitaires », passées dans le journal HO.', 'Liste limitative des prestations et tarifs annexés.', CORR,
    ['Aide à la déclaration : forfait fictif de 50,00 € HT ; **60,00 € TTC**.', 'Vacation de 2 heures à 60,00 € HT : 120,00 € HT ; **144,00 € TTC**.'], ['Facturer une prestation « d’usage » absente du mandat.']]),
  ...hono('3.12 Honoraires liés à la gestion des sinistres', [
    'Déclaration du sinistre, suivi de l’expertise, des travaux et de l’indemnité.', 'Le **bailleur** seul (éventuellement pris en charge par son assureur selon son contrat).', 'Prévus au mandat ; sinistre déclaré et suivi.', 'Au locataire.', 'Forfait, vacation ou pourcentage de l’indemnité, selon le mandat.', LIBRE, TVA, 'À la clôture du dossier ou à chaque étape, selon le mandat.', CPTA,
    ['Base : indemnité, travaux ou temps passé.', 'L’indemnité d’assurance encaissée entre-t-elle aussi dans l’assiette des honoraires de gestion ? Éviter le double prélèvement.'], CORR, ['3 heures à 60,00 € HT : 180,00 € HT ; **216,00 € TTC**.'], ['Prélever à la fois des honoraires de sinistre et des honoraires de gestion sur l’indemnité, sans base au mandat.']]),
  ...hono('3.13 Frais administratifs', [
    'Frais de dossier, d’ouverture ou de clôture de compte, d’envoi, de photocopie, de relance.', 'Jamais le locataire. Le bailleur seulement si le mandat le prévoit.', 'Prévus et chiffrés au mandat.', '**Au locataire** : frais de quittance, d’avis d’échéance, de relance, pénalités de retard, frais de dossier de sortie.',
    'Forfait ou coût réel, selon le mandat.', LIBRE, 'TVA si c’est une prestation de l’agence ; un débours se refacture à l’identique.', 'À l’événement.', CPTA, 'Liste des frais ; frais postaux réels ou forfaitaires.', CORR,
    ['Lettre recommandée refacturée au coût réel au bailleur, sur justificatif.', '« Frais de relance 15,00 € » au locataire : **0,00 €**, interdit.'], ['Porter des frais de relance au débit du compte locataire.']]),
  ...hono('3.14 Frais liés à la garantie des loyers impayés', [
    'Assurance souscrite pour le compte du bailleur contre les impayés, parfois les dégradations et la vacance. À distinguer de Visale, gratuite (fiche 08).', 'Le **bailleur** seul.', 'Adhésion écrite du bailleur ; conditions d’éligibilité du locataire respectées (fiche 08).', 'Au locataire.',
    'Taux du contrat appliqué aux loyers et charges, encaissés ou quittancés selon le contrat. Exemple fictif : 2,50 % TTC du quittancé.', 'Aucun plafond trouvé.', 'La prime n’est pas un honoraire. Régime de taxe : ' + NV + ', lire l’appel de prime de l’assureur. Une commission éventuelle de l’agence est à traiter à part.',
    'Mensuelle ou trimestrielle, puis bordereau à l’assureur.', 'Débit du compte propriétaire ; la prime est due à l’assureur. LSC : lignes d’honoraires « 2 » et « 3 », bordereau d’assurance locative.', ['Taux et assiette ; quittancé ou encaissé.', 'Date d’effet ; lots concernés.', 'Rémunération de l’agence sur ce contrat.'],
    'Prime prélevée à tort : remboursement au compte propriétaire et régularisation du bordereau.', ['910,00 € quittancés × 2,50 % = **22,75 €**.', 'Trimestre : 2 730,00 × 2,50 % = **68,25 €**.'], ['Calculer la prime sur l’encaissé alors que le contrat vise le quittancé : sous-déclaration à l’assureur.', 'Ajouter 20 % de TVA à une prime.']]),
  ...hono('3.15 Autres prestations prévues au mandat', [
    'Tout ce que le mandat ajoute : honoraires de contentieux, de vacance, de garantie de paiement, de vente d’un bien géré…', 'Le **bailleur**, dans les termes du mandat.', 'Clause claire, prix déterminé ou déterminable, prestation réalisée.', 'Au locataire. Sans clause : ne pas facturer.', null, LIBRE, TVA, null, CPTA,
    ['Chaque ligne du barème annexé.', 'Frais de contentieux : l’ANIL rappelle que l’administrateur de biens ne représente pas le bailleur en justice ; vérifier ce que recouvre la prestation.'], CORR, ['Dossier contentieux : forfait fictif de 150,00 € HT ; **180,00 € TTC**.'], ['Facturer « comme d’habitude » une prestation que ce mandat-là ne prévoit pas.']]),

  h1('4. La facture et l’avoir'),
  h2('4.1 Mentions d’une facture'),
  ...table(['Mention', 'Détail'], [['Date d’émission et numéro', 'Numéro unique, suite chronologique et continue.'], ['Date de la prestation', '—'], ['Identité de l’agence', 'Dénomination, Siren, adresse du siège, forme juridique et capital.'], ['Identité du client', 'Nom et adresse ; adresse de facturation si elle diffère.'],
    ['Numéro de TVA de l’agence', 'Sauf facture d’un montant HT de 150 € au plus.'], ['Désignation et décompte', 'Chaque prestation : quantité, prix unitaire HT, taux de TVA.'], ['Totaux', 'Total HT, TVA, total TTC ; réductions éventuelles.'],
    ['Règlement', 'Date de règlement, conditions d’escompte, taux des pénalités de retard ; indemnité forfaitaire de 40 € pour le seul client professionnel.'], ['Franchise en base', '« TVA non applicable, art. 293 B du code général des impôts ».'],
    ['Facture électronique', 'Mentions supplémentaires et calendrier : 1ᵉʳ septembre 2026 pour les grandes entreprises et les entreprises de taille intermédiaire, 1ᵉʳ septembre 2027 pour les petites et moyennes entreprises.']], [30, 70]),
  p(`Source : ${ep('F31808')} (vérifiée par l’administration le 11 août 2026). Seuil et forme de la note remise à un particulier : ${NV}.`, { size: 19 }),
  h2('4.2 L’avoir'),
  p('Une facture émise ne se modifie pas et ne se supprime pas : on l’annule, en tout ou partie, par un **avoir** (facture rectificative) qui la désigne, puis on émet si besoin une nouvelle facture. C’est la pratique comptable générale ; la procédure exacte de votre agence et de LSC est à faire préciser (§ 5.5).'),
  ...fig('f05_avoir.png', 'Avoir partiel, annoté', 'Exemple pédagogique – Document fictif.', { maxH: 300 }),
  ...legend([['Numéro d’avoir', 'Série propre ou série des factures, selon l’organisation de l’agence.'], ['Référence', 'Numéro et date de la facture corrigée.'], ['Motif', 'Écrit en clair : le client comprend sans appeler.'], ['Montant', '72,80 − 63,70 = 9,10 € HT ; TVA 1,82 € ; 10,92 € TTC.'], ['Effet', 'Crédit du compte propriétaire, visible sur le prochain compte rendu de gestion.']]),
  h2('4.3 Pour le propriétaire : la déductibilité'),
  ...table(['Régime du bailleur', 'Traitement des honoraires', 'Source'], [['Micro-foncier (revenus fonciers de 15 000 € au plus)', 'Abattement forfaitaire de 30 % : aucune charge réelle déduite.', sp('F1991')],
    ['Régime réel', 'Les honoraires de gestion versés à un administrateur de biens sont déductibles pour leur montant réel et justifié ; les primes d’assurance le sont dans une rubrique distincte ; les autres frais de gestion sont déduits forfaitairement à hauteur de 20 € par local.', BOFIP]], [30, 50, 20]),
  ...box('info', 'Conséquence pour vous', 'Le bailleur doit pouvoir justifier la nature et le montant de ce qu’il déduit : un relevé annuel ou des factures distinguant **honoraires**, **assurances** et **autres frais** lui rend service et limite les demandes en période de déclaration.'),

  h1('5. Les honoraires dans La Solution Crypto'),
  ...box('verif', 'Rappel', 'Tout ce chapitre vient de l’aide officielle (aide.crypto.fr), déjà exploitée en fiche 01, § 4.10 où figurent la procédure détaillée et les schémas d’écritures. Les écrans non publiés sont signalés.'),
  ...fig('crypto_63_facturation_honoraires_entree.png', 'Capture officielle annotée : le menu PROPRIÉTAIRE', 'Capture © Crypto, source : aide.crypto.fr, article « Facturation des honoraires (Gérance) » (version 6.3). Pastilles ajoutées pour la formation.', { maxW: 330, maxH: 240 }),
  ...table(['Votre question', 'Ce que dit l’aide officielle', 'Fiabilité'], [
    { fill: 'V', cells: ['5.1 Consulter les paramètres d’honoraires', 'Paramètres d’administration métier, onglet « Honoraires & GRL » : codes fiscalité par défaut, « TVA séparée », honoraires de gestion, honoraires 2 et 3, honoraires forfaitaires, périodicité du calcul. Onglet « Honoraires location » : montants HT ou TTC, lignes regroupées ou détaillées. L’accès dépend de vos droits.', '✔ Vérifié'] },
    { fill: 'V', cells: ['5.2 Vérifier les taux', 'Taux et assiette par défaut dans les paramètres (depuis la 6.0.10 / 6.2.2), repris sur les **mandats**. Honoraires de location : fiche LOT, onglet « Gérance ».', '✔ Vérifié ; écran du mandat à constater'] },
    { fill: 'V', cells: ['5.3 Facturer des honoraires', 'Menu PROPRIÉTAIRE > « Calcul d’honoraires » ; « Calcul d’honoraires location » pour la part propriétaire de la mise en location ; « Facturation des honoraires » pour éditer les factures.', '✔ Entrées vérifiées ; écran du calcul non publié'] },
    { fill: 'O', cells: ['5.4 Contrôler une facturation automatique', 'Aucune édition de contrôle n’est décrite. Méthode : consulter le compte propriétaire et le journal HO, recalculer un échantillon (§ 6).', '◐ Méthode de contrôle, non une fonction'] },
    { fill: 'O', cells: ['Facturer une prestation ponctuelle', 'Trois lignes d’« honoraires forfaitaires » existent dans les paramètres. La saisie d’une prestation ponctuelle pour un seul propriétaire n’est pas décrite.', '✎ À me décrire'] },
    { fill: 'V', cells: ['5.5 Annuler un calcul', 'Menu PROPRIÉTAIRE > « Annulation calcul honoraires ». Bloquée si des écritures sont lettrées. **Ne supprime jamais les honoraires forfaitaires.**', '✔ Vérifié'] },
    { fill: 'R', cells: ['Établir un avoir', 'Aucune fonction d’avoir sur honoraires n’est décrite dans l’aide.', '✎ Non documenté'] },
    { fill: 'O', cells: ['Corriger une erreur', 'L’éditeur recommande la correction par opération diverse plutôt que la suppression (fiche 01, § 4.13). Après facturation, les écritures d’honoraires sont **archivées**.', '◐ Principe vérifié'] },
    { fill: 'V', cells: ['5.6 Contrôler les écritures', 'Calcul : journal HO, débit du compte propriétaire, crédit des comptes d’honoraires 47xxx. Avec « TVA séparée » : deux lignes, HT et TVA. Comptabilité générale après « passer en compta » : débit 411, crédit 7xxx et 4457.', '✔ Vérifié'] }], [24, 56, 20], { size: 18 }),
  ...fig('f01_ecritures.png', 'Les écritures d’honoraires documentées par l’éditeur', 'Schéma repris de la fiche 01, établi d’après l’aide officielle.', { maxH: 480 }),
  ...box('warn', 'Version', 'L’entrée « Facturation des honoraires » est datée de la 6.2.4r2 dans un addendum et de la 6.2.12 dans un autre article. Sur votre 6.2.10, regardez si elle figure dans le menu PROPRIÉTAIRE ; elle sera en tout cas présente après la migration en 6.4.'),
  ...box('ask', 'Ce qu’il me faudrait pour compléter (captures anonymisées, avec l’accord de votre employeur)', ['L’écran « Calcul d’honoraires » et son résultat.', 'La zone « honoraires » d’une fiche mandat.', 'La façon dont votre agence saisit une prestation ponctuelle et établit un avoir.']),

  h1('6. Contrôler, corriger'),
  h2('6.1 Contrôle d’une facturation d’honoraires de gestion'),
  ...num(['Choisir cinq mandats : un à taux standard, un à taux dérogatoire, un avec impayé, un avec entrée ou sortie dans la période, un avec travaux.', 'Relire dans chaque mandat : taux, assiette, HT ou TTC.', 'Recalculer : base × taux ; TVA ; TTC.', 'Comparer avec la ligne du compte propriétaire (journal HO).',
    'Vérifier qu’aucune ligne n’est en double (calcul lancé deux fois) et qu’aucun mandat résilié n’est facturé.', 'Rapprocher le total des honoraires de la période du crédit des comptes d’honoraires.']),
  p('Excel : `=ARRONDI(base*taux;2)` puis `=ARRONDI(HT*1,2;2)` – onglets « Honoraires » et « HT-TVA-TTC » du classeur.', { size: 19 }),
  h2('6.2 Erreurs fréquentes'),
  ...table(['Erreur', 'Conséquence', 'Correction'], [
    ['Taux du logiciel différent du taux du mandat', 'Trop ou pas assez prélevé ; réclamation', 'Corriger la fiche mandat ; avoir ou complément'],
    ['Base quittancée au lieu d’encaissée', 'Honoraires prélevés sur des impayés', 'Avoir ; vérifier le paramétrage'],
    ['Taux TTC traité comme HT', 'Surfacturation de 20 %', 'Avoir'],
    ['Calcul lancé deux fois', 'Double prélèvement', '« Annulation calcul honoraires » si rien n’est lettré'],
    ['Part du locataire au-dessus du plafond', 'Trop-perçu à rembourser ; risque de sanction', 'Remboursement et avoir'],
    ['Frais interdits portés au locataire', 'Somme indue', 'Annulation ; remboursement'],
    ['Prime d’assurance comptée en honoraires', 'TVA à tort ; bordereau faux', 'Reclasser ; régulariser avec l’assureur'],
    ['Facture sans prestation réalisée', 'Litige avec le mandant', 'Avoir']], [36, 30, 34]),

  h1('7. Cas pratiques'),
  h3('Cas 1 (débutant) – Honoraires de gestion du mois'),
  ...table(['Rubrique', 'Contenu'], [['Contexte', 'Mandat fictif : 7 % HT des sommes encaissées. En novembre, le locataire A paie 910,00 € ; le locataire B, 600,00 € sur 760,00 € appelés.'], ['Calcul', 'A : 910,00 × 7 % = 63,70 € HT. B : 600,00 × 7 % = 42,00 € HT. Total 105,70 € HT ; TVA 21,14 € ; **126,84 € TTC**.'],
    ['Contrôle', 'Si le mandat visait le quittancé : (910,00 + 760,00) × 7 % = 116,90 € HT. L’écart de 11,20 € HT montre l’importance de l’assiette.']], [20, 80]),
  h3('Cas 2 (intermédiaire) – Entrée d’un locataire à Chatou'),
  ...table(['Rubrique', 'Contenu'], [['Contexte', 'T3 de 62 m² à Chatou. Barème fictif : visite, dossier, bail 1 500,00 € TTC ; état des lieux 320,00 € TTC ; entremise 400,00 € TTC à la charge du bailleur.'],
    ['Calcul', 'Plafonds : 62 × 12,10 = 750,20 ; 62 × 3,03 = 187,86. Moitiés : 750,00 et 160,00. Locataire : 750,00 + 160,00 = **910,00 € TTC**. Bailleur : 750,00 + 160,00 + 400,00 = **1 310,00 € TTC**.'],
    ['HT et TVA', 'Locataire : 910,00 ÷ 1,20 = 758,33 € HT ; TVA 151,67 €. Bailleur : 1 091,67 € HT ; TVA 218,33 €.'], ['Contrôle', '750,00 ≤ 750,20 ; 160,00 ≤ 187,86 ; part du locataire ≤ part du bailleur.']], [20, 80]),
  h3('Cas 3 (avancé) – Correction d’un taux erroné sur un trimestre'),
  ...table(['Rubrique', 'Contenu'], [['Contexte', 'Le mandat prévoit 7 % HT ; le logiciel a appliqué 8 % d’octobre à décembre sur 2 730,00 € encaissés. Les factures sont émises.'],
    ['Calcul', 'Facturé : 2 730,00 × 8 % = 218,40 € HT. Dû : 2 730,00 × 7 % = 191,10 € HT. Écart : 27,30 € HT ; TVA 5,46 € ; **avoir de 32,76 € TTC**.'],
    ['Démarche', ['Corriger le taux sur la fiche mandat pour l’avenir.', 'Établir l’avoir selon la procédure de l’agence ; créditer le compte propriétaire.', 'Rechercher si d’autres mandats portent le même taux erroné.', 'Informer le propriétaire par écrit.']]], [20, 80]),

  h1('8. Exercices'),
  ...num(['Studio de 25 m² à Sartrouville. Visite, dossier et bail facturés 600,00 € TTC au total. Part maximale du locataire ?', 'Même studio, état des lieux d’entrée facturé 120,00 € TTC au total. Part maximale du locataire ?',
    'Honoraires de gestion de 6 % HT sur 1 250,00 € encaissés. Calculez le HT, la TVA et le TTC.', 'Un mandat prévoit « 8,40 % TTC ». Quel est le taux HT ?', 'Une facture d’honoraires s’élève à 300,00 € TTC. Quel est le montant de la TVA ?',
    'Le locataire n’a rien payé ce mois-ci. Mandat « sur encaissements » : quels honoraires de gestion ?', 'Le propriétaire vous demande de facturer 20,00 € de frais de relance au locataire. Réponse ?', 'Le bail est reconduit tacitement. Pouvez-vous facturer des honoraires de renouvellement au locataire ?',
    'Assurance loyers impayés à 2,80 % du quittancé ; loyer et charges 1 000,00 €. Montant du mois ? Faut-il y ajouter 20 % de TVA ?', 'Travaux de 3 000,00 € TTC ; mandat : 4 % HT du montant TTC. Honoraires TTC ?']),

  h1('9. Corrigés'),
  ...table(['N°', 'Réponse', 'Explication'], [['1', '252,25 €', 'Plafond 25 × 10,09 = 252,25 ; moitié 300,00 : on retient le plus petit.'], ['2', '60,00 €', 'Plafond 25 × 3,03 = 75,75 ; moitié 60,00.'], ['3', '75,00 / 15,00 / 90,00 €', '1 250,00 × 6 % ; × 20 % ; somme.'],
    ['4', '7 %', '8,40 ÷ 1,20.'], ['5', '50,00 €', '300,00 ÷ 1,20 = 250,00 ; 300,00 − 250,00. Et non 60,00.'], ['6', '0,00 €', 'Pas d’encaissement, pas d’assiette (sauf minimum prévu au mandat).'], ['7', 'Refus', 'Frais de relance interdits à la charge du locataire.'],
    ['8', 'Non', 'Pas de nouveau bail, pas de prestation.'], ['9', '28,00 € ; non', 'C’est une prime d’assurance, pas un honoraire ; se reporter à l’appel de prime.'], ['10', '144,00 €', '3 000,00 × 4 % = 120,00 € HT ; × 1,20.']], [8, 24, 68]),

  h1('10. Tableau de synthèse et contrôles'),
  h2('10.1 Que puis-je facturer, à qui, à quelles conditions, pour quel montant ?'),
  ...fig('f05_arbre.png', 'Arbre de décision : puis-je facturer ces honoraires ?', 'Schéma réalisé pour la formation.', { maxH: 430 }),
  ...table(['Prestation', 'Au propriétaire', 'Au locataire', 'Conditions', 'Montant'], [
    { fill: 'V', cells: ['Gestion courante', '✔ Oui', '✘ Non', 'Mandat', 'Taux et assiette du mandat'] },
    { fill: 'V', cells: ['Recherche de locataire, annonces, négociation', '✔ Oui', '✘ Non', 'Mandat ; bail conclu', 'Barème'] },
    { fill: 'O', cells: ['Visite, constitution du dossier, rédaction du bail', '✔ Oui', '⚠ Oui, plafonné', 'Bail d’habitation signé', 'Locataire : MIN(moitié ; surface × 12,10 / 10,09 / 8,07 €)'] },
    { fill: 'O', cells: ['État des lieux d’entrée', '✔ Oui', '⚠ Oui, plafonné', 'Réalisé par l’agence', 'Locataire : MIN(moitié ; surface × 3,03 €)'] },
    { fill: 'R', cells: ['État des lieux de sortie', '✔ Oui, si mandat', '✘ Non', 'Sauf constat de commissaire de justice : moitié chacun', 'Mandat'] },
    { fill: 'O', cells: ['Renouvellement avec nouveau bail', '✔ Oui, si mandat', '⚠ Oui, plafonné', 'Nouveau bail nécessaire', 'Comme la rédaction du bail'] },
    { fill: 'R', cells: ['Reconduction tacite', '—', '✘ Non', 'Aucun acte', '0'] },
    { fill: 'O', cells: ['Rédaction d’un avenant', 'Si mandat', 'Non vérifié : ne pas facturer', 'À valider', 'Mandat'] },
    { fill: 'V', cells: ['Suivi de travaux', '✔ Oui, si mandat', '✘ Non', 'Travaux réalisés ; seuil', 'Pourcentage du mandat'] },
    { fill: 'V', cells: ['Sinistres, prestations complémentaires, contentieux', '✔ Oui, si mandat', '✘ Non', 'Prestation réalisée', 'Forfait ou vacation du mandat'] },
    { fill: 'O', cells: ['Assurance loyers impayés', '✔ Prime', '✘ Non', 'Adhésion du bailleur', 'Taux du contrat ; ce n’est pas un honoraire'] },
    { fill: 'R', cells: ['Quittance, avis d’échéance, relance, pénalités, frais de dossier', 'Si mandat (frais réels)', '✘ Interdit', '—', '0 pour le locataire'] }], [26, 15, 15, 22, 22], { size: 18 }),
  h2('10.2 Checklist avant de valider une facturation d’honoraires'),
  ...check(['J’ai le mandat sous les yeux : taux, assiette, HT ou TTC, fait générateur.', 'La prestation a été réalisée ; la date est connue.', 'Pour un locataire : la prestation fait partie des quatre prestations partageables.', 'Surface habitable et zone vérifiées ; double plafond calculé.',
    'Le taux saisi dans le logiciel est celui du mandat.', 'La TVA est calculée sur le HT ; les totaux sont justes au centime.', 'Les primes d’assurance et les débours ne sont pas traités comme des honoraires.', 'Aucun calcul n’a été lancé deux fois sur la période.',
    'La facture porte toutes ses mentions et un numéro dans la suite.', 'L’écriture est visible sur le compte propriétaire, dans le bon journal.', 'Toute correction passe par un avoir, jamais par une suppression.']),
  ...box('key', 'À retenir', ['Le locataire ne paie que **quatre prestations**, à l’entrée, et jamais plus que le bailleur ni que le plafond au m².', 'Plafonds 2026 : **12,10 / 10,09 / 8,07 €** par m² et **3,03 €** par m² pour l’état des lieux d’entrée, TTC.', 'Tout le reste est à la charge du bailleur, **si le mandat le prévoit**.',
    'Base, taux, HT ou TTC, encaissé ou quittancé : quatre questions à poser au mandat.', 'TVA = HT × 20 % ; HT = TTC ÷ 1,20.', 'Une prime d’assurance n’est pas un honoraire.', 'Une facture erronée se corrige par un avoir.']),

  h1('11. Points non vérifiés, sources, mise à jour'),
  ...table(['Point', 'État', 'Qui peut trancher'], [
    ['Zone d’honoraires de Houilles et de Carrières-sur-Seine', 'Fichiers ministériels contradictoires', 'Simulateur Service-Public ; responsable'],
    ['Plafonds applicables au 1ᵉʳ janvier 2027', 'Aucun arrêté trouvé au 12 décembre 2026', 'À surveiller en janvier'],
    ['Application de la moitié groupe par groupe ou sur le total', 'Lecture prudente retenue : groupe par groupe', 'Responsable'],
    ['Honoraires d’avenant à la charge du locataire', 'Non traité par les pages lues', 'Responsable ou juriste'],
    ['Régime de taxe des primes d’assurance et commission de l’agence', 'Non vérifié', 'Responsable ; assureur'],
    ['Note remise au client particulier : seuil et forme', 'Non vérifié', 'Responsable'],
    ['Avoir et prestation ponctuelle dans LSC', 'Non documentés dans l’aide', 'Responsable ; assistance Crypto'],
    ['Base et taux réels de votre agence', 'Inconnus', 'Vous, à la lecture d’un mandat']], [44, 32, 24]),
  ...table(['Sujet', 'Source', 'Vérifiée par l’administration le'], [['Frais d’agence, plafonds, affichage', sp('F375'), '12 janvier 2026'], ['Frais de retard interdits', sp('F2889'), '15 juillet 2026'], ['Rédaction du bail, quittance', sp('F920'), '1ᵉʳ octobre 2026'], ['Revenus locatifs', sp('F1991'), '15 avril 2026'],
    ['Mentions de la facture', ep('F31808'), '11 août 2026'], ['Franchise en base de TVA', ep('F21746'), '1ᵉʳ janvier 2026'], ['Frais de gestion déductibles', BOFIP, 'Version du 6 juillet 2016'], ['Paramètres et traitements LSC', '[[aide.crypto.fr|https://aide.crypto.fr]]', 'Consultée le 11 décembre 2026']], [34, 40, 26]),
  p(`Pages consultées les 11 et 12 décembre 2026. À actualiser chaque mois de janvier : plafonds d’honoraires de location, seuils de franchise de TVA ; à chaque migration : procédure LSC.`),
];

build({ enTete: 'Fiche 05 – La facturation des honoraires', maj: MAJ, titreDoc: 'Fiche 05 – La facturation des honoraires' },
  () => cover({ surtitre: 'GUIDE PRATIQUE PROFESSIONNEL – COMPTABILITÉ EN GESTION LOCATIVE', numero: 'FICHE N° 05', titre: 'La facturation des honoraires', sousTitre: 'Qui paie quoi, sur quelle base, dans quelle limite, et comment le contrôler',
    resume: 'Quinze types d’honoraires sur la même grille, les plafonds légaux de la mise en location, les calculs HT, TVA et TTC, une facture, un avoir et un mandat fictifs annotés, trois cas pratiques et dix exercices corrigés.',
    meta: [['Périmètre', 'Honoraires de location (réglementés) et de gestion (fixés par le mandat)'], ['Sources', 'Service-Public, ANIL, BOFiP, aide officielle Crypto'], ['Logiciel', 'La Solution Crypto 6.2.10, module Gérance'], ['Dernière mise à jour', MAJ], ['Fiches liées', '01 Crypto (§ 4.10) · 03 Réglementations · 06 Calculs']],
    note: 'Les taux de gestion et les barèmes cités sont fictifs. Seuls les plafonds de la part du locataire sont des données officielles.' }),
  body, 'Fiche-05_La-facturation-des-honoraires').catch(e => { console.error(e); process.exit(1); });
