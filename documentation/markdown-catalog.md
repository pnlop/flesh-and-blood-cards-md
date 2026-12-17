# Markdown catalog

[Browse the catalog](../markdown/README.md). It is generated from the JSON data maintained by [The Fab Cube and its contributors](https://github.com/the-fab-cube/flesh-and-blood-cards). The upstream CSV files are retained; the generator reads the normalized JSON exports so it can use printings, keyword IDs, and curated card relationships without duplicating the upstream CSV conversion.

## What the links mean

- A card page represents one upstream `unique_id` (one name and pitch combination). A name shared by multiple pitch versions gets a versions page, so an unqualified mention does not silently send you to one color.
- **References** and **Referenced by** come from the dataset’s curated reference table. **Related faces and paired printings** come from its printing associations. Translated pages point to English if a referenced card is not available in their language.
- Inline links in rules text are best-effort. The generator prefers matching a curated reference, then uses printed names with conservative rules for short names. It links recognized keywords in and out of bold text, including numbered forms such as `Ward 4` and selected inflections such as `fused`. Some mentions use a nickname, translation, or grammar that cannot be reliably matched. Conversely, some inline links are inferred and may be false positives. Inferred mentions do not appear in the curated backlink lists.
- The glossary uses the upstream keyword names and descriptions. Where the dataset supplies no definition, the entry says so. The glossary’s card list is based on structured keyword tags (including grants, removals, and interactions), not a count of inline matches.
- Format legality reflects the source snapshot, not a live tournament ruling. Rules and flavor text retain the original game notation: for example, `{r}` is a resource point, `{p}` is power, and `{d}` is defense. See the [upstream icon list](../json/english/icon.json).

## Regenerate or verify

From the repository root, with Python 3.10 or newer and no extra dependencies:

```sh
python helper-scripts/generate-markdown-catalog.py
python helper-scripts/generate-markdown-catalog.py --check
python helper-scripts/test-markdown-catalog.py
```

If changing the CSV data, update the JSON exports with the upstream tools first. Edit source data or the generator, not the generated pages under `markdown/`.

## Publish as a GitHub fork

1. On GitHub, use **Fork** on [the original repository](https://github.com/the-fab-cube/flesh-and-blood-cards). Creating an unrelated repository or uploading only the Markdown folder will not mark it as a fork.
2. In this local checkout, replace `YOUR-USERNAME` with your GitHub username and run:

   ```sh
   git remote add origin https://github.com/YOUR-USERNAME/flesh-and-blood-cards.git
   git push -u origin markdown-catalog
   ```

   If your fork has a different name, use its actual URL. If `origin` already points to your fork, skip the `git remote add` command. The `upstream` remote points to the original project.
3. On your fork, select `markdown-catalog` to browse the catalog. You can make that branch the default if you want the catalog link to be visible on the fork’s home page.
