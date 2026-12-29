# Building the documentation as a PDF

## Install Dependencies

You need to install these packages:

```bash
pip install mkdocs-with-pdf
pip install mkdocs-material
pip install mdx_gh_links
pip install mkdocs-pdf-export-plugin
```

## Building in a terminal

> Note that whenever you add new sections to nav in the mkdocs.yml
> (used for building the web version), you should apply those same
> edits to mkdocs-pdf.yml if you want those new sections to appear
> in the pdf too.

```bash
cd  docs
./build-docs-pdf.sh
xdg-open Handbook.pdf
```

## Building in VSCode

If you are in VSCode, you can also just run the 'Compile PDF' task. The
generated PDF will be placed in docs/pdfs/.

# Draft pages

A page for a feature that is not released yet, or that is turned off in
production, can be written now and published later. Mark it as a draft in
its front matter:

```markdown
---
title: Affiliate program
draft: true
---
```

A draft page:

- shows with `mkdocs serve`, marked DRAFT above its title;
- is left out of `mkdocs build`, so it is not on the published site, not
  in the navigation and not in the search;
- can stay in the `nav` of `mkdocs-base.yml`. The build removes it from the
  menu, and removes a section that only has draft pages.

To publish the page, remove `draft: true` (or set it to `false`). The
`draft_pages_hook.py` hook does this, and is listed in `mkdocs-html.yml`.

# Pages inside an iframe

GeoHosting shows some pages, such as a release page, inside its
announcement popup. When a page opens inside an iframe, it shows only its
content: the header, tabs, sidebars and footer are hidden, and its links
open in a new tab. The same URL opened in a browser shows the full site.
Nothing needs to be added to the URL.

This is done in `overrides/main.html` and `src/css/embedded.css`.
