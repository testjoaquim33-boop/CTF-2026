const { cover, build } = require('./lib');
const a = require('./fiche01_a'), b = require('./fiche01_b');
const MAJ = '11 décembre 2026';
build({ enTete: 'Fiche 01 – Maîtriser La Solution Crypto (Immobilier)', maj: MAJ, titreDoc: 'Fiche 01 – Maîtriser La Solution Crypto (Immobilier)' },
  () => cover({ surtitre: 'GUIDE PRATIQUE PROFESSIONNEL – COMPTABILITÉ EN GESTION LOCATIVE', numero: 'FICHE N° 01', titre: 'Maîtriser La Solution Crypto (Immobilier)', sousTitre: 'Module Gérance – interface, dossiers, comptabilité mandants',
    resume: 'Fiche de formation et de référence : navigation, fichiers de base, lecture des comptes et traitements comptables du module Gérance, avec le niveau de fiabilité de chaque procédure.',
    meta: [['Logiciel', 'La Solution Crypto (LSC) – éditeur Crypto, Nancy'], ['Versions couvertes', '6.0 à 6.4 (dernière note de version : novembre 2026)'], ['Public', 'Gestionnaire comptable débutant en gestion locative'], ['Dernière mise à jour', MAJ],
      ['Fiches liées', '04 Dépôt de garantie · 05 Honoraires · 06 Calculs · 07 Procédures comptables · 08 Impayés']],
    note: 'Aucun menu, bouton ou écriture n’a été inventé : chaque procédure indique sa source officielle ou signale qu’elle reste à compléter avec votre agence. Les exemples chiffrés et les noms sont fictifs.' }),
  () => [...a(), ...b()], 'Fiche-01_Maitriser-La-Solution-Crypto').catch(e => { console.error(e); process.exit(1); });
