# jobbot

Cherche des offres d'administrateur systèmes et réseaux / Microsoft 365 sur HelloWork et Indeed,
les note selon tes préférences, puis t'aide à postuler depuis ton propre navigateur.

## À lire avant de l'utiliser

- **Le script tourne sur ton PC**, dans un navigateur où tu es connecté à tes comptes. Il ne contient aucun mot de passe.
- **HelloWork** : recherche, notation et remplissage du formulaire ont été essayés sur le site réel. L'envoi lui-même n'a été essayé que sur des pages factices, pour ne pas envoyer de fausses candidatures.
- **Indeed** : module expérimental, jamais essayé sur le site réel, car Indeed bloque les accès depuis un serveur. Il passe la main dès qu'il a un doute.
- Les conditions d'utilisation d'Indeed et de HelloWork interdisent les robots. Le risque est la suspension de ton compte. Reste en mode `confirmation`, avec peu de candidatures par session.
- Le script ne contourne aucun contrôle anti-robot. Si un captcha apparaît, il attend que tu le résolves.

## Installation (Windows, macOS ou Linux, Python 3.11 ou plus)

```bash
pip install -r requirements.txt
```

```bash
playwright install chromium
```

Copie ensuite `config.exemple.toml` en `config.toml`, puis remplis la section `[candidat]` et place ton CV en PDF dans le dossier.

## Utilisation

1. Te connecter une fois à HelloWork et Indeed. Les sessions restent dans le dossier `profil_navigateur`.

```bash
python -m jobbot connexion
```

2. Chercher et noter les offres. Le tableau complet est écrit dans `offres.csv`.

```bash
python -m jobbot chercher
```

3. Vérifier sans rien envoyer.

```bash
python -m jobbot postuler --mode simulation
```

4. Postuler. Le script demande « Envoyer ? » avant chaque candidature.

```bash
python -m jobbot postuler
```

5. Voir où tu en es, avec la liste des offres à traiter à la main.

```bash
python -m jobbot bilan
```

Options utiles : `--site hellowork` ou `--site indeed` pour un seul site, `--max 5` pour limiter le nombre de candidatures, `--mode auto` pour envoyer sans confirmation.

## Régler tes préférences (`config.toml`)

| Section | Rôle |
| --- | --- |
| `[recherche]` | mots-clés, lieu, rayon, contrats, ancienneté des annonces |
| `[salaire]` | fourchette en euros bruts par an, et sort des annonces sans salaire |
| `[preferences]` | score minimum, intitulés attendus, années d'expérience maximum |
| `[preferences.competences]` | points par techno. Monte Azure AD ou Microsoft 365 pour les favoriser |
| `indispensables` | termes dont au moins un doit figurer dans l'annonce |
| `[preferences.exclusions]` | mots ou entreprises à écarter |
| `[candidature]` | mode, nombre maximum par session, message au recruteur |

Le score va de 0 à 100 : 40 points si l'intitulé correspond, jusqu'à 60 points pour les compétences citées.
Une offre déjà vue n'est jamais proposée deux fois (suivi dans `candidatures.db`).

## Ce que le script ne fait pas tout seul

- Les offres qui renvoient vers le site du recruteur sont listées dans `bilan` pour être faites à la main.
- Si le recruteur pose des questions, le script te laisse répondre (mode `confirmation`) ou met l'offre de côté (mode `auto`).

## Tests

```bash
python -m unittest discover -s tests
```
