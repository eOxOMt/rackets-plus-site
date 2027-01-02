# Rackets+ website

Edit the source files, then rebuild with Python 3.9 or newer. No packages are required.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

Commit the generated HTML alongside source changes. The repository root is the static site. English pages live at the root and other languages use their language code as a directory. The check command verifies translations used by templates, local links, assets and generated output without writing files.

## Editing the site

- Edit copy in `src/locales/<language>.json`. Keep the same keys across languages. Use `{email}` for the contact link. The build escapes text except for `<br>` and `<strong>` formatting.
- Edit shared metadata and navigation in `src/templates/base.html`. Page templates use Python string.Template placeholders such as `$heading`.
- To add a language, copy and translate an existing JSON file and add its code to `LANGUAGES` in `scripts/build.py`. This list controls menu order.
- To add a gallery slide, place its WebP in `screens/`, add the filename stem to the slide sequence in `scripts/build.py`, and add the corresponding Heading, Text and Alt keys in every locale.
- Edit `style.css`, `gallery.js` and `store.js` directly. Their public paths stay fixed.

For a local preview, run `python3 -m http.server 8000 --bind 127.0.0.1` and open http://127.0.0.1:8000/.
