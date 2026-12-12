import logging as logging_
import sys

from .argument_parser import get_arguments_misc, get_command, show_help
from .logging import set_logging

logger = logging_.getLogger(__name__)

def main_serve():
    from .serve import serve

    return serve()

def main_aggregate():
    from .aggregate import aggregate

    aggregate()

def main_custom_doc():
    from .custom_doc import custom_doc

    return custom_doc()

def main_search():
    from .search import search

    search()


def main_search_wiki():
    from .search_wiki import search_wiki_cli

    search_wiki_cli()


def main_doc2vector():
    from .doc2vector import doc2vector

    doc2vector()


def main_misc():
    args = get_arguments_misc()
    if args.conversion == 'myst':
        from .zensical_to_myst import zensical_to_myst

        return zensical_to_myst(args)
    from .zensical_to_latex import zensical_to_latex

    return zensical_to_latex(args)


def entry_point():
    set_logging()
    cmd = get_command()

    if cmd == 'serve':
        sys.exit(main_serve())
    elif cmd == 'aggregate':
        main_aggregate()
    elif cmd == 'custom-doc':
        sys.exit(main_custom_doc())
    elif cmd == 'search':
        main_search()
    elif cmd == 'search-wiki':
        main_search_wiki()
    elif cmd == 'doc2vector':
        main_doc2vector()
    elif cmd == 'misc':
        sys.exit(main_misc())
    elif cmd == 'help':
        show_help()
    else:
        logger.error(f"Unrecognized command: {cmd}")
