# Extrait de l'aide en ligne LSC (Crypto) – module Gérance et comptabilité

Périmètre : fichiers 1303 (fin), 1366, 2504, 1943, 1946, 1960, 2343, 2336, 2332, 2350, 1580, 2260, 8893, 2935, 6249, 145, 278, 208, 2283, 1908, 6520, 2902 lus en entier (2902 et 208 en survol), plus les addendums parcourus par mots-clés (sections Gérance et Comptabilité uniquement). Tout ce qui suit vient de ces fichiers ; les guillemets reprennent le texte de l'aide. Les addendums ont été filtrés par mots-clés : une phrase ne contenant aucun mot-clé a pu m'échapper.

## Sources (id → URL)

- 1303 : https://aide.crypto.fr/comptabilite/comptabilite-journal/
- 1366 : https://aide.crypto.fr/comptabilite/masque-de-saisie/
- 2504 : https://aide.crypto.fr/comptabilite/masquecomptable_listeg/
- 1943 : https://aide.crypto.fr/tous-modules/ecriturecompta_listeg/
- 1946 : https://aide.crypto.fr/tous-modules/compte_listeg/
- 1960 : https://aide.crypto.fr/comptabilite/journal_listeg/
- 2343 : https://aide.crypto.fr/comptabilite/codefiscalite_listeg/
- 2336 : https://aide.crypto.fr/support/plancomptadebase_listeg/
- 2332 : https://aide.crypto.fr/comptabilite/produit_listeg/
- 2350 : https://aide.crypto.fr/comptabilite/compteanalytique_listeg/
- 1580 : https://aide.crypto.fr/support/prelevement-one_off/
- 2260 : https://aide.crypto.fr/gerance/_calcul_listeg/
- 8893 : https://aide.crypto.fr/gerance/revenusfonciers/
- 2935 : https://aide.crypto.fr/gerance/adm_metier_gerance/
- 6249 : https://aide.crypto.fr/gerance/neovacom/
- 145 : https://aide.crypto.fr/organiseur/liste-des-evenements/
- 278 : https://aide.crypto.fr/organiseur/liste-des-dossiers/
- 208 : https://aide.crypto.fr/organiseur/afficheur/
- 2283 : https://aide.crypto.fr/tous-modules/entite_listeg/
- 1908 : https://aide.crypto.fr/syndic/alarmesprogramees_listeg/
- 6520 : https://aide.crypto.fr/support/declaration-legale/
- 2902 : https://aide.crypto.fr/tous-modules/adm_metier_tous_module/
- 2711 : https://aide.crypto.fr/support/addendum_v60_a_603/
- 3266 : https://aide.crypto.fr/support/addendum_v604r2/
- 3673 : https://aide.crypto.fr/addendum6/addendum_605/
- 4669 : https://aide.crypto.fr/addendum6/addendum_v6-old-3/
- 4928 : https://aide.crypto.fr/addendum6/addendum_v6-old-4/
- 5273 : https://aide.crypto.fr/addendum6/addendum_v6-old-6/
- 5481 : https://aide.crypto.fr/support/addendum_v6-old-7/
- 5523 : https://aide.crypto.fr/addendum6/addendum-des-versions-6-0-10-6-2-2/
- 5970 : https://aide.crypto.fr/addendum6/addendum_v6-old/
- 6033 : https://aide.crypto.fr/support/addendum_v624r2-6012/
- 6194 / 6476 : https://aide.crypto.fr/addendum6/addendum_v6-625-6013/ – https://aide.crypto.fr/support/addendum_v6-old-8/
- 6508 : https://aide.crypto.fr/support/addendum_v6-old-9/
- 6731 : https://aide.crypto.fr/addendum6/addendum_v6-old-10/
- 7062 : https://aide.crypto.fr/support/addendum_v6-old-11/
- 7477 : https://aide.crypto.fr/support/addendum_v6-old-12/
- 7788 : https://aide.crypto.fr/support/addendum_v6-old-13/
- 8142 : https://aide.crypto.fr/support/addendum_v6-old-15/
- 8192 : https://aide.crypto.fr/support/addendum_v6-old-16/
- 8439 : https://aide.crypto.fr/support/addendum_v6-old-17/
- 8652 : https://aide.crypto.fr/support/addendum_v6-old-18/
- 8825 : https://aide.crypto.fr/support/addendum_v6-old-19/
- 8917 : https://aide.crypto.fr/support/addendum_v6-old-20/
- 8993 : https://aide.crypto.fr/support/addendum_v6-old-21/
- 9029 : https://aide.crypto.fr/support/addendum_v6/

Doublons non exploités séparément : 2611, 326, 6127 (contenus dans 2711) ; 1842 (= 5970) ; 7981 (repris dans 8142) ; 5177, 4928 (dans 5273) ; 5367 (dans 5481) ; 3514 et 4577 (versions 5.6, points repris en 3266 et 4669).

---

## 1. Journaux

**Principe [1303]** : dans un journal, les écritures sont organisées par blocs équilibrés, passés à une même date. Les journaux sont « communs aux différentes entités ».

**Types et options (fin de 1303)** :
- « Compte de centralisation » : compte qui reçoit « la contrepartie automatique d'un bloc d'écritures ». Sur un journal de banque, on saisit le compte du client et LSC équilibre sur le compte de banque. Il fait référence au plan comptable de base. « Un journal n'a qu'un seul compte de centralisation » : il faut autant de journaux que de comptes bancaires (exemple : « 512001 BNP » et « 512002 Société Générale »).
- Avertissement : ne jamais modifier le compte de centralisation d'un journal affecté à plusieurs modules, cela masquerait les écritures en saisie comptable.
- « Affectation par activité » : cocher un module rend le journal visible seulement depuis ce module ; aucune case cochée = visible partout.
- « N° de pièce obligatoire en saisie » : empêche de valider un bloc sans numéro dans la rubrique « Pièce ».
- « N° de pièce automatique » : un numéro est proposé « lors du POMME+N » ; les numéros s'entendent par journal.
- « Code fiscalité » : ne sert qu'à lier un journal à un code fiscalité lors d'un import.
- Version 6 : « Toujours vérifier l'existence du n° de pièce » (invisible si pièce automatique cochée) et « Autoriser les doublons ».
- 6.0.5 [3673] : ce contrôle est réduit au journal, sauf pour les comptes fournisseurs où il porte sur les écritures de leur compte.
- 6.3.5 [8192] : nouveau paramètre de journal « Vérifier existence date et montant pour écritures fournisseurs » (même date, même journal, même compte fournisseur).

**Liste des journaux [1960]** : accessible « depuis le menu comptabilité » ; boutons « Créer », « Aller à… » (vers « masques comptables ») et « Masques programmés ».

**Codes de journaux** : aucune liste des journaux livrés ne figure dans les fichiers de ce lot. Codes rencontrés au fil du texte seulement :
- « HO » : les honoraires forfaitaires y sont passés [2935].
- « QT », « QP » : journaux de type « quittancement » (« QT, QP, etc… ») [2711].
- « OD » : écritures automatiques de compensation du DG [5273].
- « CL » : journal de clôture [6033].
- Journal(aux) « CAF » : journaux d'encaissement CAF déclarés en paramètres, séparés par une virgule, « uniquement en 6.2 » [6194].
- « journal de type 2, soit de type trésorerie » [8439].

## 2. Plan comptable de base et comptes

- **Plan de base [2336]** : liste accessible « depuis le menu comptabilité » ; il « permet de définir une norme commune à toutes les comptabilités ». Bouton « Appliquer » : crée les comptes sélectionnés dans l'entité choisie ; sans sélection, LSC prend tous les comptes. LSC est livré avec un plan de base « qu'il est possible d'importer par l'administration ». Après création, « il n'y a plus de lien dynamique » entre plan de base et plan de l'entité. Les classes et sous-classes des balances utilisent le plan de base.
- **Liste des comptes [1946]** : accessible par « comptabilité, … compte » ou « Menu compta, …consultation des comptes ». « Créer » : impossible pour les comptes liés à d'autres fiches (locataires, propriétaires, copropriétaires). Boutons : « Courrier », « Imprimer » (extraits de compte ; « Imprimer en ancien mode » ; « Imprimer échéanciers » ; destinations « A l'imprimante », « Aperçu page par page », « Aperçu PDF », « Vers des fichiers PDF », « Vers des événements »), « Calculer » et « Recalculer le solde », « Lien internet » (publication service client), « Mettre dans plan de base ».
- 6.3.8 [8825] : « Calculer – Solde à date » sur la liste des comptes, avec ou sans DG, « utile pour une vérification de la pointe ».
- **Types de reprise** : seule mention dans ce lot : le raccourci « Nouveau locataire » créait le compte en « reprise de solde » au lieu de « reprise des écritures non lettrées » (corrigé 6.3.9 [8917]) ; la clôture contrôle les comptes en reprise de solde ayant des écritures lettrées non équilibrées [6508]. Pas de définition des types de reprise dans ces fichiers.
- **Numéros de comptes cités** :
  - 47xxx : compte de trop-perçu, « qui ne doit servir qu'à cette gestion » [2935].
  - 411xx : comptes propriétaires (« un propriétaire avec plusieurs comptes 411xx ») [8893] ; « 41x » compte propriétaire [8893] ; « 411 » client en comptabilité générale [3266].
  - 165xxx : « Compte Dépôt de garantie (165xxx) » [2711, 8825].
  - 820000 : compte cité en lien avec l'écriture locataire et le 165 [2711].
  - 512001, 512002, 512999 (compte commun) [1303].
  - 401EDF, 600000, 445610 : exemples de masques [1366].
  - 450 (syndic) [1366] ; classe 6 (SCI) [8893] ; 702999 (anomalie corrigée) [8192].
- **Comptes analytiques [2350]** : numéro alphanumérique de 10 caractères. En Gérance : case « Reversé au propriétaire » (non cochée : les écritures restent au crédit du compte propriétaire et ne sont pas payées) et « Masqué à l'impression » (cartouche « pour mémoire, détenu pour votre compte » sur le relevé de gérance). Analytiques cités : « 47Prov » (provisions conservées) [5523, 5970] et « Loc_parti » [3266].

## 3. Codes fiscalité

Aucune liste complète dans ce lot (2343 dit seulement que le fichier des fiscalités est « utilisé pour de nombreux automatismes » et livré « avec un réglage par défaut »). Codes rencontrés :

| Code | Sens donné par l'aide | Source |
|---|---|---|
| 30 | cité pour les provisions sur charges (« 3 lignes pour le code 30 » après régularisation) | 3673 |
| 31, 3PLNC, 39CL | codes d'un exemple de formule conditionnelle « [31]+3PLNC-39CL » ; sens non précisé | 8893 |
| 3TF | taxe foncière (code par défaut de la ligne 227) | 8893 |
| 32TOM | taxe d'ordures ménagères appelée au locataire | 8893 |
| 32TOMP | taxe payée par le propriétaire (module « Taxe foncière ») | 8893 |
| 38T5, 38T10, 38T19, 38T20 | factures de travaux déductibles selon le taux de TVA (ligne 9 ou 224) | 8893 |
| 38RE | code à créer pour la rénovation énergétique (lignes 9bis / 224bis) | 8893 |
| 39ND | code présent sur l'état (ligne 230) mais absent de la liste LSC | 8893 |
| 99 | écriture de solde des locataires partis ; crédit propriétaire « sans clé et code fiscalité 99 » en réaffectation de charges | 8439, 6508 |
| 41R | TVA (révision simulée) | 5970 |
| 41P | TVA provisoire sur la période de révision, créé en 6.0.2 | 2711 |
| 20 | « code générique (20) » loyer / provisions | 6731 |
| 32ASC | exemple de la fonction vRepartition ; sens non précisé | 2711 |

Les codes 3H, 3ML et DG ne figurent pas dans les fichiers de ce lot. Honoraires 1, 2, 21, 3, 31 : voir section 7.

Actions sur la liste des écritures [1943] : « Changer fiscalité » (avec recalcul possible du « Dont récupérable sur locataire », « Dont TVA », « Dont déductible ») et « Recalculer fiscalité ».

## 4. Masques de saisie et saisie comptable

**Masques [1366, 2504]**
- Un masque est associé à un journal et une entité ; c'est un « modèle de pièce comptable » utilisable ponctuellement ou programmé.
- Champs : « Nom », « Immeuble » (Gérance et Saisonnier ; si renseigné, les lignes propriétaires exigent un code fiscalité), « libellé par défaut » avec variables #d, #m, #t, #s, #a, « Journal pour règlement auto » (6.0.1), « Racine par défaut ».
- 8 colonnes : n° de ligne, compte, débit, crédit, « Figé », code fiscalité, analytique, clé de répartition (Gérance uniquement). La dernière ligne est la contrepartie. Un masque de 2 lignes doit avoir ses deux lignes figées.
- Onglet « programmation » : nombre d'échéances (0 = permanent), 10 fréquences, « Prochaine Echéance », « Fin de mois ».
- Utilisation : menu déroulant à droite du mot « Compte », ou lettre « M » dans la rubrique compte puis tabulation. Si toutes les lignes sont figées, seules Date, Pièce, Libellé et Banque sont saisissables.
- « Masques programmés » (depuis la liste des journaux) puis « Traiter la sélection ».
- Modèles de masque : « Créer » (sans entité, comptes du plan de base) puis « Appliquer » à une ou plusieurs entités.
- 6.0.11/6.2.3 [5970] : bouton « Modifier le masque » au lancement d'un masque.

**Saisie comptable (éléments épars, addendums)**
- « CTRL N » : création d'un bloc / numéro de pièce automatique [6508, 5970].
- « CTRL+F » sur une ligne : crée un événement sur le tiers du compte et le lie à l'écriture [2711] ; « ctrl + f » cité aussi pour les « pièces comptables » [5970].
- « FICON » tapé dans la rubrique « libellé » : retrouver un locataire depuis un colocataire (6.0.4r2) [3266].
- Alerte si le locataire appelé a une date de préavis (6.0.4r2) ; paramètre « Activer le contrôle des comptes en saisie (G) » [3266].
- « Menus » puis « Utilitaires » : « Importer un fichier de rejets SEPA » (CAMT 054, 6.0.6r1 [4669]), « Lire un fichier TLMC » [2711].
- « Menus » puis « cycle rapide » (APL ou CAF) [6249].
- Encaissement différent du solde : bouton « Compenser chaque écriture sélectionnée à » choisi automatiquement s'il y a de la TVA (6.3.4) [8142].
- Depuis un compte : bouton « Options », « aller à… saisie comptable » ouvre le bloc en surlignant l'écriture (6.3.0) [6731].

**Modifier / supprimer**
- Liste des écritures : « Supprimer » n'est visible que connecté en administrateur, avec mot de passe et sous contraintes de suppression [1943].
- Saisie : option « Supprimer ligne » ; il n'est plus possible de supprimer une ligne pointée ou lettrée (6.0.11/6.2.3) [5970].
- Écriture lettrée : le compte locataire devient non saisissable ; le code fiscalité ne peut être remplacé que par un code « propriétaire » (6.0.4r2) [3266].
- « alt + clic » sur la liste des soldes progressifs : modification d'un libellé d'écriture [5481].
- Annulation de clôture : « il vaut mieux corriger par des OD que de supprimer un bloc d'écritures » [3673].
- Procédure générale de modification ou de contrepassation d'une écriture : NON DOCUMENTÉ dans les fichiers de ce lot.

## 5. Liste des écritures [1943]

- Accès « via le menu comptabilité ». Depuis 6.0.3, aucune recherche par défaut : la liste s'ouvre avec 0 écriture [2711].
- Menu « Actions » : « Ouvrir dans une application », « Imprimer » (« Fiches », « Liste », « Plus… »), « Sélection », « Trier », « Supprimer ».
- « Aller à… » : comptes liés, événements ; lots ou immeubles depuis 6.3.7 [8652].
- Boutons spécifiques : « Changer fiscalité », « Recalculer fiscalité », « Changer clé de répartition », « Calculer » (balance débits/crédits), « Pièce comptable ».

## 6. Brouillard d'encaissement et prélèvements

**Prélèvement One/Off [1580]**
- Nécessite les modules SEPA et Extranet. Activation : fiche entité, onglet « Comptabilité, TPE & TIP », rubrique « Autoriser… » ; ICS, IBAN et BIC obligatoires (1er onglet).
- Le locataire clique sur « Paiement par prélèvement unique » sur l'extranet. Relève : chaque soir à minuit (multi-postes) ou à la connexion (monoposte).
- Traitement : accès « Menu Comptabilité, puis Compta … », choisir « prélèvements ONE/OFF » ; bouton « Vérifier les prélèvements en attente » ; cocher les lignes ; générer le fichier de prélèvement ; définir le journal (ou « journal d'encaissement TPE » de l'entité) ; « Comptabiliser ». Les écritures ne sont passées qu'en validant le brouillard en le quittant.
- 6.0.4r2 [3266] : contrepartie banque unique si plusieurs demandes comptabilisées ensemble.

**Automate Connectic [1580]** : paiements récupérés chaque nuit dans le brouillard, option « Autres » ; autorisation utilisateur « brouillard de saisie : voir les mvts des autres ».

**Autres apports des addendums**
- Import de virements reçus CAMT 054 depuis le brouillard ; pièce « VRT AAA MM JJ » (6.0.2) ; paramètre « Exclure les balises PDNG pour les virements reçus » [2711] ; virement instantané RRCT (6.0.4r2) [3266].
- Raccourcis Gérance « Prélèvement locataires », « Paiement », « Paiement facture », « Paiement acompte » avec choix du mode de règlement (6.0.3) [2711].
- Normes SEPA : prélèvement 008.001.08 et virement 001.001.09 à partir du 6 octobre 2025 (6.3.8) [8825].

## 7. Administration métier – Gérance [2935]

Accès cité dans les addendums : « menu paramètres, préférences et administration, administration métier, Gérance, configuration gérance ».

**Onglet « Gérance »**
- « Calcul des acomptes en gérance » : quittancement total, quittancement propriétaire, loyer seul ou « Solde du compte ».
- « Régularisation de charges (lots isolés) » : cocher autorise la multi-régularisation.
- « Régularisation de charges » : « Mettre à jour les provisions du lot après régularisation », « Autoriser les consommations négatives ».
- « Révision des loyers en gérance » : « Mettre à jour le loyer du lot lors de la révision du locataire » ; « Autoriser la révision en cours de période » (deux lignes de loyer, avant et après révision).
- « Quittancement : calcul de TVA » : arrondi par ligne.
- « Trop perçus » : journal et compte 47xxx. Le trop-perçu est crédité au propriétaire « puis immédiatement extourné » vers ce compte ; réaffectation au calcul d'honoraires, ou, avec « Reverser au propriétaire à l'appel de loyer et au changement de mois », à l'appel de loyer (service automatique au 1er du mois à 00h).
- Depuis 6.3.2r1 [7477] : données DG déplacées vers l'onglet « DG » ; paramètre « Toujours utiliser le numéro de facture de l'entité ».

**Onglet « Relevé de gérance »**
- « Regrouper écritures Syndic » ; « Présentation des dépenses, rappeler la date ».
- Formats 1 à 7 et 4b ; le format 8 est le format 1 avec « Regrouper les honoraires » [2711]. Format 1 : par lot et fiscalité ; 2 : par lot et locataire ; 3 : idem en couleur, avec « Exclure du solde les écritures non propriétaires » ; 4 : sans détail des lots, colonnes « Récup/Loc » et « Dont TVA », situation locative imprimée à la suite ; 4b : « dont déductible » ; 5 et 6 : pour institutionnels ; 7 : mixte 3 et 6.
- « Présenter les DG sur les relevés de gérance » : « détenu par nos soins » / « détenu par vos soins ».
- « Paramètres d'édition » : « Forcer l'édition des relevés sans mouvement », « Joindre les PJs aux relevés de gérance », « Exclure les écritures lettrées » (indispensable avec le trop-perçu).
- « Situation locative » : formats n°1, horizontal, n°2, n°3 ; un second format paysage ajouté en 6.0.7 [5273]. Obtenue par « menu propriétaire, éditer situation locative » ou par la case « Editer une situation locative à la suite de l'extrait » du compte propriétaire.

**Onglet « Honoraires & GRL »**
- Codes fiscalité par défaut des honoraires ; colonne « TVA séparée » (deux lignes HT + TVA sur le compte propriétaire).
- « Honoraires de gestion » : calculés sur les encaissements.
- « Honoraires 2 & 3 » : lignes 2/21 et 3/31, pour l'assurance locative (GLI) et la vacance ; « Calculer honos 2 et 3 sur quittancement ».
- « Honoraires forfaitaires » : trois lignes, passés dans le journal HO ; l'annulation d'un calcul d'honoraires ne les annule jamais.
- « Calcul des honoraires de gérance » : « Sur la périodicité de paiement », « Sur la périodicité d'extrait de compte », « Créer une ligne par mandat ».
- « Assurance locative » : référence du contrat, compagnie. « Propriétaire non occupant (PNO) » : formats « Multiris bailleur » ou « Format 1 ». « GRL1 & GRL2 », « GRL gestion » : a priori plus utilisés.
- Ajouts : taux d'honoraires de gestion et assiette par défaut (6.0.10/6.2.2) [5523] ; « Ne pas mettre la formule de calcul » (6.3.1r2) [7062] ; n° de sociétaire GALIAN (6.3.0) [6731].

**Autres onglets**
- « Planning » : baux commerciaux, avec « tenir compte de la périodicité du lot pour calculer le quittancement locataire », « autoriser les provisions sur charges en % du loyer », « autoriser le quittancement provisoire par période ».
- « Menu Négociateur », « VTI », « EDL », « Honoraires location », « Taxe foncière » : non détaillés ici (renvois ou hors comptabilité).
- « Remboursement DG » (6.0.7) [5273] : journal des refacturations, grille des retenues.
- « CAF » : codes fiscalité du loyer, meublé / non meublé (6.3.4) [8142].
- Rubrique « Refacturation locataire… » : date de prise en compte des factures (6.3.3) [7788].

Paramétrage des relances : NON DOCUMENTÉ dans cette page.

## 8. Revenus fonciers [8893, 2260]

- États livrés : 2072-S, 2072-C, 2072-CRL, « Projet 2044 » (identité), (indivisaire), 2044S (P.R.U.) et (I.S.). Les meublés ne sont pas gérés.
- Import de l'état : menu Propriétaire, « Revenus fonciers : calcul », bouton « + » puis « Ouvrir ».
- Onglet « Etat » : codes action 00, 01, 02, 06 (ou 11), 12, 13, 14 (forfait par local, valeur 20). Formules conditionnelles entre crochets, exemple ligne 227 : « [3TF]+32TOM-32TOMP ».
- Onglet « Options » : calcul par identité (défaut), par compte, « Calcul par indivisaire », « Déclaration HT », « Etat locatif : afficher les lots secondaires ». Case du mandat « ignorer ce mandat dans les déclarations ».
- Calcul : bouton « Vérifier…. » à utiliser avant tout calcul (« Vérifier les codes fiscalités », « Vérifier les locataires partis », vérification des dépenses), puis choix de l'entité et « tout traiter ». En cas de changement de base de calcul, choisir « supprimer ».
- Rénovation énergétique : sélectionner les écritures puis « Changer fiscalité » vers 38RE (cocher « mettre en annexe »).
- Vérification : menu propriétaire, « Revenus fonciers : édition » ; double-clic pour modifier ; case « Validé ».
- Impression : « à l'imprimante », « Aperçu page par page », « Aperçu PDF », « vers des fichiers PDF », « Vers des événements » (modèle « *** Revenus fonciers ») ; en masse par « Imprimer liasses » [2260]. Actions « Export fichier » / « Import fichier ».
- Module SCI : menu « SCI », option « Revenus fonciers : calcul ».

## 9. CAF – Neovacom [6249]

- Prérequis : version 6.2.5 ou 6.0.13, module activé sur le store, poste technique.
- Paramétrage : fiche Entité, « Onglet CAF » ; chemin d'accès et case « Radiation à l'enregistrement du préavis » dans « menu paramètres, préférences et administration, administration métier, Organiseur, Configuration SMTP, fax, SMS, onglet Postes techniques ».
- Réception des bordereaux AL/APL : saisie comptable, « MENUS », « cycle rapide » (APL ou CAF), bouton « Importer un fichier CAF ». Totaux des lignes sélectionnées à partir de 6.2.7.
- Raccourcis « Export CAF » (fichier « CAF12 », révision annuelle) et « Export CAF impayés » (fichier « CAF32 », locataires présents avec plus de trois mois de retard). Fichier « CAF42 » de radiation généré à « Validation d'un départ » ou « Validation des départs ».

## 10. Événements, dossiers, afficheur, alarmes

- F7 [145] : événements du jour, tous utilisateurs ; « Conclure » chronote l'événement ; menu « Expédier ».
- F9 [278] : dossiers du module actif ; bouton « Facturer ».
- F5 [208] : afficheur (« À traiter », « À traiter plus tard », « Pour contrôle », « Pour info », « Transaction TPE ») ; « Menu outils », « Mot de passe » : mot de passe temporaire de mutation des lots communs Gérance/Syndic.
- Alarmes [1908] : automatiques (délai en jours, destinataires) et manuelles ; bouton « Regénérer ».
- Déclaration légale [6520] : abonnement « Legal connect », envoi quotidien des fournisseurs dont le C.A. dépasse 3000 €.

## 11. Entités comptables [2283]

Liste accessible « depuis le menu comptabilité », affichée selon le module actif. « Créer » sauf en Syndic (entité créée depuis la fiche immeuble). « Aller à » les factures rattachées. Onglets de la fiche entité cités ailleurs : « données de base », « Comptabilité, TPE et TIP », « CAF ». « Cloisonnement comptable » des entités par utilisateur : « Configuration générale », onglet « Généraux » [2902].

## 12. Droits utilisateurs et mots de passe

- 2902 ne décrit ni droits ni mots de passe utilisateurs (seul le « Cloisonnement comptable »).
- Suppression dans les listes : après « validation du mot de passe » ; pour les écritures, réservée à l'administrateur [1943].
- Fiche utilisateur : « brouillard de saisie : voir les mvts des autres », « recevoir les messages système » [1580].
- Boutons « Recopier autorisations » sur les onglets « autorisations d'accès (1) » et « (2) » [6033].
- Mot de passe obligatoire pour le délettrage de tous les comptes [2711] ; pour supprimer des échéanciers depuis une liste (6.3.3) [7788] ; pour l'archivage des exercices hors ligne (6.3) [6731].
- Description complète de la fiche utilisateur : NON DOCUMENTÉ dans les fichiers de ce lot.

## 13. Nouveautés des addendums par thème

**Quittancement / appel de loyers**
- 6.0.2 : quittancement provisoire par période ; périodicité du lot [2711].
- 6.3.3 : entrée « Refacturation des charges » du menu « Locataire », bouton « Créer les lignes de quittancement » [7788].
- 6.3.9–6.4.2 : option mettant le n° de pièce des écritures d'appel sur l'avis d'échéance [8917].

**Révision des loyers**
- 6.0.2 : révision en cours de période [2711].
- 6.2.6 : blocage des lots classés F et G [6508].
- 6.3.8 : avec « Conditions de révision à la hausse uniquement », le DG n'est plus révisé [8825].

**Encaissements / trop-perçu**
- 6.0.4r2 : locataires partis, analytique « Loc_parti » [3266].
- 6.0.11/6.2.3 : encaissements postérieurs à la fin de préavis = trop-perçus ; échéanciers locataires via « Sélection des encaissements à échéance » [5970].
- 6.2.5 : journal CAF [6194].

**Impayés / rejets**
- 6.0.6r1 : import de rejets de prélèvements, les écritures d'impayés sont passées [4669].
- 6.3.4 : dans le rapprochement CAMT 053, rejets de prélèvement (IDDT) avec code de rejet et montant impayé ; avec communication, passage par le module d'impayé ; sinon message « La communication de cet impayé n'est pas renseignée. Comptabiliser quand même ? » [8142].
- 6.3.6r1 : impayé UPDD/IDDT sans communication = anomalie au rapport, aucune écriture [8439].

**Relances**
- 6.0.5 : bouton d'export en relance d'impayés ; sujet du courrier repris du modèle [3673].
- Fonctionnement du module : NON DOCUMENTÉ.

**Départ / préavis / DG**
- 6.0.5 : paramètre « Calculer la date de fin de préavis selon l'article 641 du Code de Procédure Civile » ; compensation du départ par période et fiscalité [3673].
- 6.0.7 : entrée « Remboursement des DG » du menu « locataires » (retenues, nouvelle adresse, comptabilisation, courriers), puis remboursement par le module de paiement, « locataires créditeurs et remboursables » [5273].
- 6.3.6r1 : « Solder les locataires partis » [8439].

**Honoraires**
- 6.0.2 : honoraires de mise en location depuis le menu propriétaire ; message si l'annulation est bloquée par des écritures lettrées [2711].
- 6.2.4r2 : entrée « facturation des honoraires » du menu propriétaire ; les écritures sont ensuite archivées [6033].

**Paiement des propriétaires / module de paiement**
- 6.0.3 : case « Exclure les acomptes » [2711].
- 6.0.5 : sauvegarde de la saisie et bouton « reprise de saisie » ; message de rappel de génération du fichier bancaire [3673].

**Relevé de gérance**
- 6.3.4 : format 7, « Prendre toujours le libellé du code fiscalité » [8142].

**Rapprochement bancaire / pointage**
- 6.0.5 : deux accès, classique (manuel) et « AUTO » par fichier CAMT 053 (« Menu comptabilité, rapprochement bancaire, bouton AUTO ») ; catégories virements reçus, prélèvements reçus, impayés chèque, impayés prélèvements, autres, tous ; bouton « Comptabiliser et pointer » [3673].
- 6.3.4 : case « Pointer les lignes non identifiées par montant » [8142].
- 6.3.8 : raccourci « CTRL + » pour incrémenter la référence [8825].

**Lettrage** : délettrage automatique excluant les comptes de trop-perçu ; mot de passe pour tout délettrer [2711]. Procédure de lettrage manuel : NON DOCUMENTÉ.

**Clôture / archivage**
- 6.0.2 : clôture impossible si le lettrage du compte trop-perçu est déséquilibré [2711].
- 6.0.5 : annulation de clôture déconseillée, comptes à relettrer [3673].
- 6.2.6 : contrôle des comptes en reprise de solde [6508].
- 6.3.0 : « Archivage des exercices hors ligne » [6731].

**Balance, pointe**
- Balance âgée : « Ne pas exclure les écritures lettrées » (6.0.6r1) [4669].
- Balance des fonds mandants : corrections [3673, 6033].
- Pointe : nouveau visuel et options (6.3.4R1) [8142] ; calcul en détail par entité corrigé (6.3.6r1) [8439].

**GLI / PNO** : bordereau PNO en .txt (6.0.4r2) [3266] ; bordereau GALIAN .CSV (6.3.0) [6731] ; journal vide par défaut sur le bordereau d'assurance locative [2711].

**Fournisseurs / factures** : facturation électronique (onglet « Facture E. » de la fiche tiers, réception de factures, bouton « comptabiliser », statut 30) en 6.3.9 à 6.3.11r2 [8917, 9029].

## 14. Raccourcis clavier rencontrés

| Touche | Effet | Source |
|---|---|---|
| F5 | afficheur | 208 |
| Shift + F5 | créer une ligne dans le mémento | 208 |
| F7 | liste des événements du jour | 145 |
| Shift + F7 | seulement mes événements | 145 |
| F9 | liste des dossiers | 278 |
| F4 | planning de rendez-vous | 2902 |
| CTRL (Pomme) + 1 à 5 | Gérance, Syndic, Transaction, Saisonnier, Comptabilité | 2711 |
| POMME+N / CTRL N | nouveau bloc, pièce automatique proposée | 1303, 6508 |
| CTRL + F | en saisie : événement lié à l'écriture ; pièces comptables | 2711, 5970 |
| CTRL + S / CTRL + P | passer d'une fiche à l'autre sans revenir à la liste | 4669 |
| CTRL + (rapprochement) | incrémenter la référence de lettrage/pointage | 8825 |
| CTRL + clic / CTRL + Shift + clic | fixer le tri sur « Destinataire » (ordre inverse avec Shift) | 8893 |
| Shift / CTRL (Cmd) | sélection continue / discontinue | 208, 8142 |
| alt + clic | modifier un libellé (soldes progressifs) | 5481 |
| « M » + tabulation | liste des masques | 1366 |

## 15. Entrées de menus du module Gérance explicitement nommées

- **Menu « Locataire »** : « Refacturation des charges » [7788] ; « Remboursement des DG » [5273] ; « Départ d'un locataire » [5273] ; « Validation d'un départ » et « Validation des départs » [6249]. Fonctions citées sans que le menu soit nommé : appel de loyer, « appel direct », révision de loyer, régularisation des lots isolés (boutons « Ajouter », « Quittancer »), « Solder les locataires partis ».
- **Menu « Propriétaire »** : « Revenus fonciers : calcul », « Revenus fonciers : édition » [8893] ; « éditer situation locative » [2935] ; « facturation des honoraires » [6033] ; calcul des honoraires de mise en location [2711] ; « Propriétaire – Brouillard des dépenses – Appels de fonds – Comptabiliser » [5273] ; « Taxe foncière » (classée sous PROPRIETAIRE dans l'addendum, menu non nommé) [5523] ; « Déclaration d'occupation », depuis la liste des mandats de gestion [7062].
- **Menu « Comptabilité » / « Compta »** : liste des écritures, des comptes (« consultation des comptes »), des journaux, des entités, plan comptable de base, produits, comptes analytiques ; « rapprochement bancaire » ; brouillard d'encaissement (« Menu Comptabilité, puis Compta … »). Le module de paiement (« paiement des propriétaires ») est cité sans chemin de menu.
- **Saisie comptable, bouton « Menus »** : « Utilitaires » (« Importer un fichier de rejets SEPA », « Lire un fichier TLMC ») ; « cycle rapide ».
- **Menu « Paramètres »** : « préférences et administration, administration métier » ; « préférences utilisateur », « modification des raccourcis » [6249].
- **Menu « SCI »** : « Revenus fonciers : calcul » [8893].
- Menus « Fichier » et « Traitement » : seule mention « fichier, afficheur, préférences & administration… » [8893] ; aucun menu « Traitement » nommé dans ce lot.

## Thèmes non documentés (dans les fichiers de ce lot)

- Extourne / contrepassation comme fonction utilisateur : NON DOCUMENTÉ dans l'aide en ligne. Le mot « extourné » n'apparaît que pour le mécanisme automatique du trop-perçu [2935] ; aucune occurrence dans les addendums.
- Liste des journaux livrés avec leurs codes : NON DOCUMENTÉ (codes épars seulement).
- Liste complète des codes fiscalité ; codes 3H, 3ML, DG : NON DOCUMENTÉ dans ce lot.
- Définition des types de reprise des écritures : NON DOCUMENTÉ dans ce lot.
- Diagnostic comptable : NON DOCUMENTÉ (aucune occurrence dans les addendums).
- Procédure de lettrage manuel et de rapprochement manuel pas à pas : NON DOCUMENTÉ (seulement des évolutions ponctuelles).
- Module de relances locataires (niveaux, frais, paramétrage) : NON DOCUMENTÉ.
- Procédure complète de l'appel de loyers, du calcul d'honoraires et du paiement propriétaires : NON DOCUMENTÉ ici (seulement paramètres et corrections).
- Clôture d'exercice pas à pas : NON DOCUMENTÉ (seulement contrôles et annulation).
- Liasse comptable : NON DOCUMENTÉ (« liasse » ne désigne que les revenus fonciers et les AG de syndic).
- Droits utilisateurs détaillés : NON DOCUMENTÉ.
- Rejet de prélèvement et rapprochement bancaire : documentés uniquement par les addendums (6.0.5, 6.0.6r1, 6.3.4, 6.3.6r1), pas par une page dédiée dans ce lot.
