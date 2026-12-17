# Markdown catalog

[Browse the catalog](../markdown/README.md). It is generated from a pinned snapshot of the JSON data maintained by [The Fab Cube and its contributors](https://github.com/the-fab-cube/flesh-and-blood-cards). The generator uses the exports listed in [`data/upstream.json`](../data/upstream.json), not the upstream CSVs or CSV conversion tools. The manifest records the source repository, commit, and SHA-256 of each input (with LF line endings). Other inherited files are retained for reference and are not updated by the snapshot command.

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

The generator verifies the pinned inputs before building. Edit the generator for changes to Markdown output; do not hand-edit the generated pages or the upstream snapshot files.

## Update the upstream snapshot

Updates are deliberate; do not merge the upstream branch into the library just to refresh card data. Start with a clean working tree. In a fresh clone of the library, add the `upstream` remote once if it does not already exist:

```sh
git remote add upstream https://github.com/the-fab-cube/flesh-and-blood-cards.git
```

Fetch upstream, inspect the available changes, and select a full 40-character commit SHA from an upstream branch. Replace `FULL_UPSTREAM_COMMIT_SHA` in the commands below:

```sh
git fetch upstream
git log --oneline -10 upstream/develop
python helper-scripts/generate-markdown-catalog.py --update-source FULL_UPSTREAM_COMMIT_SHA
python helper-scripts/generate-markdown-catalog.py
python helper-scripts/generate-markdown-catalog.py --check
python helper-scripts/test-markdown-catalog.py
```

The refresh command copies only the pinned JSON inputs from that commit and rewrites the manifest; it does not merge history or touch the CSVs. Review and commit the manifest, changed JSON files, and regenerated Markdown together. The manifest and catalog index then point to the same source commit.
