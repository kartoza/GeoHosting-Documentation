# -*- coding: utf-8 -*-
"""**Leave draft pages out of the published site.**

.. tip::
   A page whose front matter has ``draft: true`` is shown by
   ``mkdocs serve``, marked DRAFT by MkDocs, and is left out
   of ``mkdocs build``: it is not written to the site, it is removed from
   the navigation, and it is not in the search index. Remove the line, or
   set it to ``false``, to publish the page.
"""

import logging

from mkdocs.structure.files import InclusionLevel
from mkdocs.structure.nav import Section
from mkdocs.structure.pages import Page
from mkdocs.utils.meta import get_data

__copyright__ = "Copyright 2026, Kartoza"
__license__ = "GPL version 3"
__email__ = "info@kartoza.com"
__revision__ = '$Format:%H$'

log = logging.getLogger('mkdocs')

serving = False


def on_startup(command, dirty):
    """Remember whether the site is being served or built.

    :param command: The MkDocs command being run: build, gh-deploy or serve.
    :type command: str

    :param dirty: Whether only changed files are being rebuilt.
    :type dirty: bool
    """
    global serving  # pylint: disable=global-statement
    serving = command == 'serve'


def is_draft(file):
    """Tell whether a documentation file is marked as a draft.

    :param file: A documentation page file.
    :type file: mkdocs.structure.files.File

    :returns: True when its front matter has ``draft: true``.
    :rtype: bool
    """
    _, meta = get_data(file.content_string)
    return meta.get('draft') is True


def on_files(files, config):
    """Mark the draft pages, so ``mkdocs build`` leaves them out."""
    for file in files.documentation_pages():
        if is_draft(file):
            file.inclusion = InclusionLevel.DRAFT
            log.info('Draft page: %s', file.src_uri)
    return files


def prune(items):
    """Remove draft pages, and the sections left empty, from nav items.

    :param items: Navigation items: sections, pages and links.
    :type items: list

    :returns: The items that are published.
    :rtype: list
    """
    published = []
    for item in items:
        if isinstance(item, Page) and item.file.inclusion.is_excluded():
            continue
        if isinstance(item, Section):
            item.children = prune(item.children)
            if not item.children:
                continue
        published.append(item)
    return published


def on_nav(nav, config, files):
    """Take the draft pages out of the navigation of a built site."""
    if serving:
        return nav
    nav.items = prune(nav.items)
    nav.pages = [
        page for page in nav.pages
        if not page.file.inclusion.is_excluded()]
    # Link each page to its new neighbours for the previous/next footer.
    for index, page in enumerate(nav.pages):
        page.previous_page = nav.pages[index - 1] if index else None
        page.next_page = (
            nav.pages[index + 1] if index + 1 < len(nav.pages) else None)
    return nav

