# Flesh and Blood Markdown

A browsable Markdown library for the Flesh and Blood trading card game. Start with the **[card catalog](markdown/README.md)** to find cards by language and name or browse the keyword glossaries.

## Use the library

- Each card and pitch combination has its own Markdown file under [`markdown/`](markdown/). Where a name has multiple pitch versions, its versions page links to each one.
- Rules text links to recognizable card names and keywords. Each page also includes available printings, artists, and format legality from the source snapshot. Inline matches are best-effort; curated references and backlinks are labeled separately.
- Read the files on GitHub or use the `markdown/` directory in a local Markdown viewer that supports relative links. The catalog does not need a running service or a connection to the upstream repository.

## Source and maintenance

The card data comes from [The Fab Cube and its contributors](https://github.com/the-fab-cube/flesh-and-blood-cards). This project maintains its Markdown catalog independently. The [source manifest](data/upstream.json) records the exact upstream commit and the JSON input files used to build it. Format legality is a snapshot, not live tournament guidance.

To rebuild from the pinned inputs with Python 3.10 or newer:

```sh
python helper-scripts/generate-markdown-catalog.py
```

See the [maintenance guide](documentation/markdown-catalog.md) to verify the catalog or deliberately update to a newer upstream snapshot. Other inherited CSVs and tooling remain available in this checkout but are not needed to browse or build the catalog.
