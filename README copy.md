# Wortblitz

A timed vocabulary game for English speakers learning German at A2 level. It runs in the browser as a single page, with no build step or install.

## Game modes

- **Match:** pair German words with their English meanings against the clock.
- **der · die · das:** a noun appears with its English meaning, and you pick the right article. Keys 1, 2 and 3 work too.

Switch modes above the word groups on the start screen. Full rules are in the game under "All the rules".

## Running it

Double-click `index copy.html` to open it in your browser. To serve it over HTTP instead:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/index%20copy.html`.

GitHub Pages only serves `index.html` as a site's home page, so the page needs that name if you want it at the site root.

## Word data

All words are in `data copy/vocab.js`, one row per word:

```js
{ "de": "der Hund", "en": "dog", "topic": "Nature & Weather", "art": "der", "noun": "Hund", "pl": "die Hunde" }
```

| Field | Meaning |
|---|---|
| `de` | German word as shown on the tile |
| `en` | English meaning |
| `topic` | Group it appears in. A new topic name creates a new group |
| `art`, `noun` | Nouns only. Rows with these appear in the der/die/das drill |
| `pl` | Plural, shown in the lookup popup and study list |

Word rules:

- Masculine and feminine forms share a row when English uses one word for both (`der Kollege / die Kollegin` = colleague).
- They get separate rows when English has two words (`der Kellner` = waiter, `die Kellnerin` = waitress).
- Verbs sit in the topic they fit. Verbs with no clear topic are in Everyday Verbs.
- Plural-only nouns and nouns with more than one possible article have no `art`, so they stay out of the drill.

## Adding a word

1. Add a row to `data copy/vocab.js`. Each `de` value must be unique.
2. Run the data check:

   ```bash
   python3 "check_data copy.py"
   ```

Each topic needs 20 to 120 words. The check also lists the Wortliste headwords that aren't in the game.

## Sources

The German words come from the Goethe-Zertifikat A2 Wortliste (`wortliste_a2.md`). That list has no English, so the translations and topics are unofficial, as are the articles added for nouns the list gives without one. Please check them before relying on them.

Items that don't work as a pair were left out: abbreviations, clock-time and date examples, and words with no single English equivalent, such as `all-` and some prepositions.

## Saved progress

Progress, favourites and settings are saved in your browser's `localStorage` under keys starting with `wortblitz-`. They stay on your device, and the game sends no data anywhere. Web fonts load from Google Fonts.
