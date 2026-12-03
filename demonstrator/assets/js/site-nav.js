/*
 * Shared navigation for every demonstrator page.
 *
 * THIS IS THE ONLY FILE YOU EDIT TO CHANGE A MENU.
 * Page paths are written relative to the demonstrator/pages/ folder,
 * so the same entry works from every page, however deep it is.
 *
 * A page shows the menus by including two placeholders:
 *   <nav aria-label="Main navigation" data-site-nav></nav>
 *   <nav class="vu-subnav" data-subnav="vu"></nav>      (optional)
 * See demonstrator/ADDING_PAGES.md for the full guide.
 */
(function () {
  // Top menu, shown on every page. `style` is one of:
  //   'nav-home'      the Home button
  //   'nav-primary'   highlighted button (add 'nav-wp2' for the WP2 colour)
  //   'nav-secondary' grey, less prominent link
  var MAIN_MENU = [
    { label: 'Home', page: 'home/index.html', style: 'nav-primary nav-home' },
    { label: 'WP1 · Monitoring', page: 'work-packages/wp1.html', style: 'nav-secondary' },
    { label: 'WP2 · Knowledge & models', page: 'work-packages/wp2/index.html', style: 'nav-primary nav-wp2' },
    { label: 'WP3 · Diagnostics', page: 'work-packages/wp3.html', style: 'nav-primary nav-wp3' },
    { label: 'WP4 · Systems engineering', page: 'work-packages/wp4.html', style: 'nav-secondary' },
    { label: 'WP5 · Demonstrator', page: 'work-packages/wp5.html', style: 'nav-secondary' }
  ];

  // Second menu bar for a group of related pages. A page picks one with
  // data-subnav="<key>". Add a new key here to create a new group.
  var SUB_MENUS = {
    vu: {
      title: 'VU research demonstration',
      back: { label: '← Back to WP2', page: 'work-packages/wp2/index.html' },
      links: [
        { label: 'Overview', page: 'work-packages/wp2/vu.html' },
        { label: 'Ontology', page: 'tools/ontology.html' },
        { label: 'Knowledge graph', page: 'tools/knowledge-graph.html' },
        { label: 'SPARQL queries', page: 'tools/sparql-queries.html' },
        { label: 'Query builder', page: 'tools/query-builder.html' }
      ]
    },
    ut: {
      title: 'University of Twente research demonstration',
      back: { label: '← Back to WP2', page: 'work-packages/wp2/index.html' },
      links: [
        { label: 'Overview', page: 'work-packages/wp2/university-of-twente.html' },
        { label: 'Capella model', page: 'tools/capella-model.html' }
      ]
    }
  };

  // ---- Nothing below needs changing when you add pages. ----

  var script = document.currentScript;
  var pagesRoot = new URL('../../pages/', script ? script.src : location.href);

  function link(item, className) {
    var a = document.createElement('a');
    var url = new URL(item.page, pagesRoot);
    a.href = url.href;
    a.textContent = item.label;
    if (className) a.className = className;
    if (url.pathname === location.pathname) a.setAttribute('aria-current', 'page');
    return a;
  }

  function render() {
    document.querySelectorAll('nav[data-site-nav]').forEach(function (nav) {
      nav.textContent = '';
      MAIN_MENU.forEach(function (item) { nav.appendChild(link(item, item.style)); });
    });
    document.querySelectorAll('nav[data-subnav]').forEach(function (nav) {
      var menu = SUB_MENUS[nav.getAttribute('data-subnav')];
      if (!menu) return console.warn('site-nav.js: unknown sub-menu "' + nav.getAttribute('data-subnav') + '"');
      nav.textContent = '';
      nav.setAttribute('aria-label', menu.title);
      if (menu.back) nav.appendChild(link(menu.back, 'subnav-back'));
      var title = document.createElement('span');
      title.textContent = menu.title;
      nav.appendChild(title);
      menu.links.forEach(function (item) { nav.appendChild(link(item)); });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', render);
  else render();
})();
