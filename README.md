# Leçons Gemini

Projet séparé du projet Kindle (`devoirsSohan`). Il fait deux choses :

1. **Une page de tuteur vocal** (`tuteur/index.html`) : Sohan ou Shams choisit une leçon à venir, puis révise à l'oral avec Gemini (micro, voix, photo du cahier), et obtient un bilan qu'il peut envoyer par WhatsApp.
2. **L'e-mail « Leçons à venir »** pour Sohan : toutes les leçons et devoirs à venir classés par matière, le cahier de textes récent, le texte des documents dans le corps du mail et les documents en pièce jointe. Il n'est envoyé **que s'il y a du nouveau**. Il est pensé pour être lu par l'enceinte Google Home Speaker (« Hey Google, parlons. Lis mon dernier e-mail Leçons à venir et interroge-moi »).

Il ne se connecte ni à Pronote ni à Classroom : il lit les fichiers `lecons/sohan.json` et `lecons/shams.json` publiés par le projet Kindle. Il tourne une demi-heure après chaque passage du projet Kindle.

## Réglages (une seule fois)

**Settings › Pages** : *Source* = **GitHub Actions**.

**Settings › Secrets and variables › Actions › New repository secret** :

| Secret | Valeur |
|---|---|
| `SOURCE_URL` | l'adresse de la page Kindle de Sohan (celle du favori), terminée par `/` |
| `PAGE_SLUG` | un mot secret au choix (ex. `tuteur-8f3k2`) : la page sera à `https://nadirgv.github.io/leconsGemini/<PAGE_SLUG>/` |
| `MAIL_USER` | l'adresse Gmail qui envoie l'e-mail |
| `MAIL_PASSWORD` | un mot de passe d'application de ce compte Gmail (myaccount.google.com › Mots de passe des applications) |
| `MAIL_TO_SOHAN` | l'adresse qui reçoit les leçons (pour un test : la tienne) |

Puis **Actions › Leçons Gemini › Run workflow**.

Sur chaque appareil, ouvrir la page tuteur, puis **Réglages** : coller la clé API Gemini (aistudio.google.com) et le numéro WhatsApp du parent.

## Démo locale

```
python lecons.py --demo DOSSIER   # DOSSIER contient lecons/sohan.json (ex. site/demo du projet Kindle en démo)
```
