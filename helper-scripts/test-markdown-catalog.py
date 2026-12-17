#!/usr/bin/env python3
"""Integration tests for catalog content and relative links."""

import importlib.util
import json
from pathlib import Path
import posixpath
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    'catalog', Path(__file__).with_name('generate-markdown-catalog.py')
)
catalog_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog_module)


class MarkdownCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = catalog_module.Catalog()
        cls.catalog.build()

    def card_page(self, name, lang='english'):
        uid, = [uid for uid, c in self.catalog.cards[lang].items() if c['name'] == name]
        return self.catalog.pages[self.catalog.card_paths[lang, uid]]

    def test_inline_card_and_keyword_links(self):
        page = self.card_page('Aegis, Archangel of Protection')
        self.assertRegex(page, r'create 2 \[Spectral Shield\]\(.*?\.md\) tokens')
        self.assertRegex(page, r'\*\*\[Ward 4\]\(.*?/ward-x--.*?\.md\)\*\*')
        self.assertIn('— Double-faced printing', page)
        self.assertRegex(self.card_page('Spectral Shield'), r'## Referenced by\n[\s\S]*\[Aegis, Archangel of Protection\]')

    def test_unspecified_pitch_links_to_versions(self):
        page = self.card_page('Mugenshi: RELEASE')
        self.assertRegex(page, r'\[Whelming Gustwave\]\(.*?--versions-.*?\.md\)')

    def test_translation_links_and_infixed_keyword_value(self):
        page = self.card_page('Auge von Ophidia', 'german')
        self.assertRegex(page, r'\[English\]\(.*?/english/cards/e/eye-of-ophidia--.*?\.md\)')
        self.assertRegex(page, r'\*\*\[sortiere 2 um\]\(.*?/sortiere-x-um--.*?\.md\)\*\*')

    def test_snapshot_accepts_crlf_but_rejects_modified_json(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / 'pin.json'
            data = root / 'cards.json'
            manifest.write_text(json.dumps({
                'repository': catalog_module.UPSTREAM_URL,
                'commit': 'a' * 40,
                'files': {data.name: catalog_module.source_digest(b'[]\n')},
            }), encoding='utf-8')
            with patch.multiple(catalog_module, ROOT=root, SOURCE_MANIFEST=manifest, SOURCE_FILES=(data.name,)):
                data.write_bytes(b'[]\r\n')
                self.assertEqual(catalog_module.verify_source()['commit'], 'a' * 40)
                data.write_bytes(b'[{}]\n')
                with self.assertRaisesRegex(ValueError, 'cards.json'):
                    catalog_module.verify_source()

    def test_all_relative_markdown_links_resolve(self):
        pages = {p.as_posix() for p in self.catalog.pages}
        broken = []
        for path, content in self.catalog.pages.items():
            for match in re.finditer(r'(?<!\\)\]\(([^)\s]+\.md)\)', content):
                target = match[1]
                if target.startswith(('http://', 'https://')):
                    continue
                resolved = posixpath.normpath(posixpath.join(path.parent.as_posix(), target))
                if resolved.startswith('../'):
                    if (catalog_module.OUTPUT / resolved).is_file():
                        continue
                elif resolved in pages:
                    continue
                broken.append((path.as_posix(), target))
        self.assertFalse(broken, f'{len(broken)} broken links; first examples: {broken[:10]}')


if __name__ == '__main__':
    unittest.main()
