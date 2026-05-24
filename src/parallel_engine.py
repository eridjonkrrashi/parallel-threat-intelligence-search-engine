from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from src.crawler import fetch_url
from src.parser import extract_text, tokenize
from src.indexer import build_partial_index, merge_indexes


def process_page(url_html_pair: tuple[str, str]) -> dict[str, set[str]]:
    """
    CPU-side page processing:
    extracts text, tokenizes it, and builds a partial index.
    """
    url, html = url_html_pair

    if not html:
        return {}

    text = extract_text(html)
    tokens = tokenize(text)

    return build_partial_index(url, tokens)


def run_parallel(
    urls: list[str],
    fetch_workers: int = 8,
    process_workers: int = 4
) -> dict[str, set[str]]:
    """
    Parallel version:
    - ThreadPoolExecutor handles network I/O.
    - ProcessPoolExecutor handles CPU-heavy parsing/indexing.
    """
    with ThreadPoolExecutor(max_workers=fetch_workers) as executor:
        fetched_pages = list(executor.map(fetch_url, urls))

    fetched_pages = [
        page for page in fetched_pages
        if page[1]
    ]

    with ProcessPoolExecutor(max_workers=process_workers) as executor:
        partial_indexes = list(executor.map(process_page, fetched_pages))

    return merge_indexes(partial_indexes)