# Adding your own page to the demonstrator

You only touch two places:

1. **Your new HTML file**: copied from the template.
2. **`assets/js/site-nav.js`**: one line so the page appears in a menu.

Every page reads its menus from `site-nav.js`, so you never edit menus in other pages.

## Step 1: Copy the template

```sh
cp demonstrator/pages/templates/page-template.html demonstrator/pages/tools/my-page.html
```

Pick the folder by what the page is about:

| Folder | Use for |
| --- | --- |
| `pages/work-packages/` | A work package page (`wp1.html` … `wp7.html`) |
| `pages/work-packages/wp2/` | WP2 partner pages (one level deeper, see note below) |
| `pages/tools/` | Interactive tools and detail pages (graph, queries, models, …) |

Use lowercase names with dashes, e.g. `fault-tree.html`.

> **Note on depth:** the template uses `../../` to reach `assets/`, which is right for
> `pages/tools/` and `pages/work-packages/`. In a folder one level deeper (e.g.
> `pages/work-packages/wp2/`), change every `../../` into `../../../`.

## Step 2: Write the content

In your new file:

- Change `<title>My page title · ZORRO</title>`.
- Replace the text inside `<main>…</main>`. Each `<section>` becomes a white card.
- Remove the line `<nav class="vu-subnav" data-subnav="vu"></nav>` if you do not want a second menu bar.
- Leave the `<header>` and `<footer>` alone. The menu is filled in automatically.
- Keep the HTML readable: one block element (`<section>`, `<h2>`, `<p>`, `<li>`, …) per line,
  indented with two spaces, like the existing pages.

Put files where they belong:

| What | Where | Link from a page in `pages/tools/` |
| --- | --- | --- |
| Images | `assets/images/` | `../../assets/images/figure.png` |
| PDFs and other documents | `assets/docs/` | `../../assets/docs/report.pdf` |
| Page-specific JavaScript | `assets/js/` | `<script src="../../assets/js/my-page.js"></script>` |
| Extra styles | add to `assets/css/landing.css` (text pages) or `style.css` (all pages) | (already loaded) |
| RDF/OWL source data | `data/source/` | `../../data/source/WP5KG.ttl` |

## Step 3: Add it to a menu

Open `demonstrator/assets/js/site-nav.js`. Paths there are always written **from the
`pages/` folder**, e.g. `tools/my-page.html`.

**Top menu (every page):** add a line to `MAIN_MENU`:

```js
{ label: 'WP6 · My topic', page: 'work-packages/wp6.html', muted: true },
```

Leave out `muted: true` to make the item bold green, like Home and WP2.

**An existing second menu bar** (e.g. the VU tools): add a line to its `links`:

```js
vu: {
  ...
  links: [
    ...
    { label: 'My page', page: 'tools/my-page.html' }
  ]
}
```

**A new second menu bar** for your own group of pages: add a new key to `SUB_MENUS`

```js
saxion: {
  title: 'Saxion research demonstration',
  back: { label: '← Back to WP2', page: 'work-packages/wp2/index.html' },
  links: [
    { label: 'Overview', page: 'work-packages/wp2/saxion.html' },
    { label: 'My page', page: 'tools/my-page.html' }
  ]
}
```

and put `<nav class="vu-subnav" data-subnav="saxion"></nav>` in each of those pages.

The current page is highlighted automatically.

## Step 4: Check it

```sh
python3 -m http.server 8000        # from the repository root
```

Open <http://localhost:8000/demonstrator/>, click through to your page and check:

- the menu appears and your page is in it,
- images and links load (no broken images),
- it also works with `?pi=true` added to the address (the touchscreen mode used on the demonstrator Raspberry Pi).

Pages must be opened through the server. Opening the file directly does not work for the tools.

Then run the automatic checks from the repository root:

```sh
pip install rdflib pytest   # once
pytest
```

`tests/test_links.py` reports any broken link, image, script or menu entry, with the
page and the path. The same tests run on GitHub for every push (see the **Actions** tab).

## Checklist

- [ ] Copied from `pages/templates/page-template.html`
- [ ] `../../` paths match the folder depth
- [ ] Title and content changed
- [ ] Entry added in `assets/js/site-nav.js`
- [ ] Images in `assets/images/`, not next to the page
- [ ] Tested on the local server, with and without `?pi=true`
- [ ] `pytest` passes

## Renaming or moving a page

Update its path in `site-nav.js` and search for links to it in other pages
(`grep -rn "old-name.html" demonstrator/pages`). If the old address may be bookmarked,
add it to the `moved` list in the repository's `404.html`.
