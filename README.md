# Rackets+

Rackets+ is a free scorekeeping app for iPhone and Apple Watch. It supports **tennis, pickleball, table tennis, badminton, and squash**. You can keep score without an internet connection or an account.

<img src="screens/setup.webp" width="190" alt="Setting up a match on iPhone"> <img src="screens/score.webp" width="190" alt="Tennis score of 30–15 on iPhone"> <img src="screens/watch.webp" width="150" alt="Keeping score on Apple Watch">

## How it works

1. **Set up a match.** Pick a sport, choose singles or doubles, and select which device will keep score if you go offline.
2. **Tap to score.** Record each point on your iPhone or Apple Watch. If you tap the wrong side, undo the last rally.
3. **Review the result.** Find past matches in History. If you ended a match too soon, open it and undo the last rally to keep playing.

Keep both apps open for live scoring across devices. After playing offline, open both apps to sync your match.

Rackets+ is available in English, French, Japanese, Korean, Spanish, Simplified Chinese, and Traditional Chinese.

## Website development

This repository contains the Rackets+ website, including the app tour, support guide, and privacy policy in all seven languages.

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
