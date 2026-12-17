"""Génère la version en ligne de patriciaancel.fr depuis la maquette (artifact).

Usage : python3 build.py <source index.html> <dossier de sortie>
- retire tout élément marqué data-draft (info manquante)
- remplace le titre, ajoute les balises pour Google et les réseaux
- écrit robots.txt et sitemap.xml
- échoue si une étiquette « à compléter » subsiste
"""
import json
import sys
from datetime import date
from pathlib import Path

from bs4 import BeautifulSoup

SITE = "https://patriciaancel.fr/"
TITLE = "Sexologue et hypnose arrêt du tabac à Montpellier | Patricia Ancel"

src, out = Path(sys.argv[1]), Path(sys.argv[2])
soup = BeautifulSoup(src.read_text(encoding="utf-8"), "html.parser")

for el in soup.select("[data-draft]"):
    el.decompose()

soup.title.string = TITLE
tag = soup.find("meta", attrs={"name": "claude:search"})
if tag:
    tag.decompose()

desc = soup.find("meta", attrs={"name": "description"})
description = desc["content"]


def add_after(ref, name, **attrs):
    new = soup.new_tag(name, **attrs)
    ref.insert_after("\n", new)
    return new


last = add_after(desc, "link", rel="canonical", href=SITE)
for prop, content in [
    ("og:type", "website"),
    ("og:locale", "fr_FR"),
    ("og:url", SITE),
    ("og:title", TITLE),
    ("og:description", description),
    ("og:image", SITE + "patricia-ancel.jpg"),
]:
    last = add_after(last, "meta", property=prop, content=content)

ld = soup.find("script", attrs={"type": "application/ld+json"})
data = json.loads(ld.string)
data["url"] = SITE
data["image"] = SITE + "patricia-ancel.jpg"
ld.string = "\n" + json.dumps(data, ensure_ascii=False) + "\n"

html = soup.decode(formatter="minimal")
if "à compléter" in html or soup.select("[data-draft], .todo"):
    sys.exit("ERREUR : une étiquette « à compléter » subsiste dans la version en ligne")

out.mkdir(parents=True, exist_ok=True)
(out / "index.html").write_text(html, encoding="utf-8")
(out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(out / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f"  <url><loc>{SITE}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n"
    "</urlset>\n",
    encoding="utf-8",
)
# fichiers annexes (images) et réglages GitHub Pages
import shutil
for f in src.parent.iterdir():
    if f.is_file() and f.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".svg", ".ico"}:
        shutil.copy2(f, out / f.name)
(out / "CNAME").write_text("patriciaancel.fr\n", encoding="utf-8")
(out / ".nojekyll").write_text("", encoding="utf-8")
print("OK", len(html), "octets")
