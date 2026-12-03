"""Check that every local link, image, script and data file used by the site exists.

Run with:  pytest tests/test_links.py
"""
import json
import re
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest

SITE = Path(__file__).resolve().parents[1] / 'demonstrator'
PAGES = sorted(SITE.glob('pages/**/*.html')) + [SITE / 'index.html', SITE / 'webvowl/index.html']
LINK_ATTRS = {'href', 'src', 'data'}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in LINK_ATTRS and value:
                self.links.append(value)
            if name == 'id':
                self.ids.add(value)


@lru_cache(maxsize=None)
def parse(path):
    parser = Links()
    parser.feed(path.read_text(encoding='utf-8'))
    return parser


def resolve(base, link):
    """Return the local file a link points to, or None for external links."""
    parts = urlsplit(link)
    if parts.scheme or parts.netloc or link.startswith(('#', 'mailto:', 'javascript:', 'data:')):
        return None
    target = (base / unquote(parts.path)).resolve()
    if parts.path.endswith('/'):
        return target  # a folder prefix, e.g. '../../data/source/' + name in a script
    return target / 'index.html' if target.is_dir() else target


def rel(path):
    return path.relative_to(SITE.parent)


@pytest.mark.parametrize('page', PAGES, ids=lambda p: str(p.relative_to(SITE)))
def test_page_links_exist(page):
    broken = []
    for link in parse(page).links:
        target = resolve(page.parent, link)
        if target is None:
            continue
        if SITE not in target.parents:
            broken.append(link + '  (outside demonstrator/, so it breaks if that folder changes)')
            continue
        if not target.exists():
            broken.append(link)
            continue
        fragment = urlsplit(link).fragment
        if fragment and target.suffix == '.html' and fragment not in parse(target).ids:
            broken.append(link + '  (no element with this id)')
    assert not broken, f'{rel(page)} has broken links:\n  ' + '\n  '.join(broken)


@pytest.mark.parametrize('page', [p for p in PAGES if 'pages' in p.parts], ids=lambda p: str(p.relative_to(SITE)))
def test_page_uses_shared_scripts_and_menu(page):
    html = page.read_text(encoding='utf-8')
    assert 'assets/js/pi-mode.js' in html, 'every page must load pi-mode.js (touchscreen mode)'
    assert 'assets/js/site-nav.js' in html, 'every page must load site-nav.js (menus)'
    assert 'data-site-nav' in html, 'add <nav aria-label="Main navigation" data-site-nav></nav> to the header'


def site_nav_entries():
    text = (SITE / 'assets/js/site-nav.js').read_text(encoding='utf-8')
    return re.findall(r"page:\s*'([^']+)'", text), re.findall(r'data-subnav="(\w+)"', ''.join(
        p.read_text(encoding='utf-8') for p in PAGES)), text


def test_menu_entries_point_to_existing_pages():
    pages, _, _ = site_nav_entries()
    missing = [p for p in pages if not (SITE / 'pages' / p).exists()]
    assert not missing, 'assets/js/site-nav.js refers to pages that do not exist: ' + ', '.join(missing)


def test_sub_menus_used_by_pages_are_defined():
    _, used, text = site_nav_entries()
    undefined = sorted({key for key in used if not re.search(r'\b%s:\s*\{' % key, text)})
    assert not undefined, 'data-subnav keys missing from SUB_MENUS in site-nav.js: ' + ', '.join(undefined)


def test_example_query_paths_exist():
    examples_file = SITE / 'data/browser/examples.json'
    broken = []
    for example in json.loads(examples_file.read_text(encoding='utf-8')):
        context = example.get('context') or {}
        for link in (example['file'], context.get('image'), context.get('overview')):
            target = link and resolve(examples_file.parent, link)
            if target and not target.exists():
                broken.append(link)
    assert not broken, 'data/browser/examples.json has broken paths (relative to that file):\n  ' + '\n  '.join(broken)


def test_script_paths_exist():
    """Tool scripts run inside pages/tools/, so their '../../' paths are resolved from there."""
    broken = []
    for script in sorted((SITE / 'assets/js').glob('*.js')):
        for link in re.findall(r"""['"](\.\./\.\./[^'"]+)['"]""", script.read_text(encoding='utf-8')):
            if script.name == 'site-nav.js':
                continue  # resolved relative to the script itself; checked above
            target = resolve(SITE / 'pages/tools', link)
            if target and not target.exists():
                broken.append(f'{script.name}: {link}')
    assert not broken, 'Scripts refer to missing files:\n  ' + '\n  '.join(broken)
