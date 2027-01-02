import argparse
import json
import os
import re
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
LANGUAGES = ("en", "zh-Hans", "zh-Hant", "es", "ja", "ko", "fr")
EMAIL = "dj.junedu@gmail.com"


def folder(lang):
    return ROOT if lang == "en" else ROOT / lang


def template(name):
    return Template((SOURCE / "templates" / f"{name}.html").read_text().rstrip())


def translate(text):
    escaped = escape(text, quote=False).replace('"', "&quot;")
    for tag in ("<br>", "<strong>", "</strong>"):
        escaped = escaped.replace(escape(tag), tag)
    return escaped.replace("{email}", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')


def render(lang, page, locales):
    locale = locales[lang]
    prefix = "" if lang == "en" else "../"
    links = []
    for code, other in locales.items():
        if code != lang:
            href = os.path.relpath(folder(code) / f"{page}.html", folder(lang))
            links.append(f'<a lang="{code}" hreflang="{code}" href="{href}">{other["name"]}</a>')

    values = locale[f"{page}Page"]
    home = page == "index"
    if home:
        slide = template("slide")
        slides = [
            slide.substitute(prefix=prefix, image=image, heading=values[image + "Heading"],
                             text=values[image + "Text"], alt=values[image + "Alt"])
            for image in ("home", "setup", "options", "edit", "result", "history", "detail", "settings")
        ]
        content = template(page).substitute(values, prefix=prefix, slides="\n".join(slides))
    else:
        content = template(page).substitute(values) + "\n" + template("footer").substitute(locale)

    return template("base").substitute(
        locale, lang=lang, prefix=prefix, title=values["title"],
        version=12, links="\n".join(links),
        scripts=template("scripts").substitute(prefix=prefix) if home else "",
        content=content,
    ) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Verify without writing files")
    args = parser.parse_args()
    locales = {}
    for lang in LANGUAGES:
        source = SOURCE / "locales" / f"{lang}.json"
        locales[lang] = json.loads(source.read_text(), object_hook=translate_fields)

    pages = {}
    for lang in locales:
        for page in ("index", "rulebook", "support", "privacy"):
            path = folder(lang) / f"{page}.html"
            try:
                pages[path] = render(lang, page, locales)
            except KeyError as error:
                raise SystemExit(f"{lang}/{page}: missing translation {error}") from error

    for path, html in pages.items():
        for link in re.findall(r'(?:href|src)="([^"]+)"', html):
            if link.startswith(("mailto:", "https://")):
                continue
            if link.startswith("#") and f'id="{link[1:]}"' in html:
                continue
            target = (path.parent / link.split("?")[0]).resolve()
            if target not in pages and (target.suffix == ".html" or not target.is_file()):
                raise SystemExit(f"{path}: broken link to {link}")
        if args.check and (not path.exists() or path.read_text() != html):
            raise SystemExit(f"{path} is out of date. Run python3 scripts/build.py")

    if not args.check:
        for path, html in pages.items():
            path.parent.mkdir(exist_ok=True)
            path.write_text(html)
    print(f"{'Checked' if args.check else 'Built'} {len(pages)} pages")


def translate_fields(fields):
    for key, value in fields.items():
        if isinstance(value, dict):
            continue
        if isinstance(value, list) and value:
            if not all(isinstance(item, str) and item.strip() for item in value):
                raise SystemExit(f"Invalid list translation for {key}")
            items = "\n".join(f"<li>{translate(item)}</li>" for item in value)
            fields[key] = f"<ul>\n{items}\n</ul>"
            continue
        if not isinstance(value, str) or not value.strip():
            raise SystemExit(f"Empty or invalid translation for {key}")
        fields[key] = translate(value)
    return fields


if __name__ == "__main__":
    main()
