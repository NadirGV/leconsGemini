"""Projet leconsGemini : page de tuteur vocal (Gemini) et e-mail « Leçons à venir ».

Il ne se connecte ni à Pronote ni à Classroom : il lit les leçons publiées par le projet
Kindle (devoirsSohan), dans <page Kindle>/lecons/sohan.json et shams.json.

Variables d'environnement (secrets GitHub, voir README) :
  SOURCE_URL     adresse de la page Kindle de Sohan, ex. https://nadirgv.github.io/devoirsSohan/xxxx/
  PAGE_SLUG      chemin secret de la page tuteur dans ce projet
  MAIL_USER, MAIL_PASSWORD, MAIL_TO_SOHAN   pour l'e-mail (facultatif)

Démo locale : python lecons.py --demo DOSSIER_SOURCE   (dossier contenant lecons/sohan.json)
"""
import json
import os
import shutil
import sys
import urllib.error
import urllib.parse
import urllib.request

import mail_lecons

ICI = os.path.dirname(os.path.abspath(__file__))


def lecteur(source):
    """Renvoie lire(chemin relatif) -> bytes ou None, sur le web ou dans un dossier local."""
    def lire(chemin):
        try:
            if source.startswith("http"):
                url = source.rstrip("/") + "/" + urllib.parse.quote(chemin.lstrip("/"))
                with urllib.request.urlopen(url, timeout=60) as r:
                    return r.read()
            with open(os.path.join(source, chemin), "rb") as f:
                return f.read()
        except (urllib.error.URLError, OSError) as err:
            print("Introuvable :", chemin, err)
            return None
    return lire


def main():
    demo = "--demo" in sys.argv
    source = sys.argv[sys.argv.index("--demo") + 1] if demo else os.environ.get("SOURCE_URL", "").strip()
    slug = os.environ.get("PAGE_SLUG", "demo").strip().strip("/")
    if not source:
        sys.exit("SOURCE_URL manquant (adresse de la page Kindle de Sohan).")
    lire = lecteur(source)
    dossier = f"site/{slug}"
    os.makedirs(dossier, exist_ok=True)
    shutil.copy(os.path.join(ICI, "tuteur", "index.html"), os.path.join(dossier, "index.html"))

    for eleve in ("sohan", "shams"):
        brut = lire(f"lecons/{eleve}.json")
        if not brut:
            print(f"{eleve} : pas de leçons publiées pour l'instant.")
            continue
        with open(os.path.join(dossier, f"{eleve}.json"), "wb") as f:
            f.write(brut)
        print(f"{eleve} : leçons récupérées.")
        if eleve == "sohan":
            data = json.loads(brut)
            base = os.environ.get("PAGES_URL", "").strip()
            if not base and "/" in os.environ.get("GITHUB_REPOSITORY", ""):
                owner, repo = os.environ["GITHUB_REPOSITORY"].split("/", 1)
                base = f"https://{owner.lower()}.github.io/{repo}"
            url_etat = f"{base.rstrip('/')}/{slug}/mail-sohan.json" if base else ""
            try:
                mail_lecons.envoyer(data, "Sohan", os.environ.get("MAIL_TO_SOHAN", "").strip(), dossier,
                                    url_etat, lire, demo=demo)
            except Exception as err:  # l'e-mail ne doit jamais empêcher la publication de la page
                print("E-mail : étape ignorée suite à une erreur :", err)

    with open("site/index.html", "w", encoding="utf-8") as f:
        f.write("<!doctype html><meta name='robots' content='noindex'><title>.</title>")
    with open("site/robots.txt", "w") as f:
        f.write("User-agent: *\nDisallow: /\n")


if __name__ == "__main__":
    main()
