from src.crawler import fetch_url
from src.parser import extract_text, tokenize
from src.indexer import build_partial_index, merge_indexes


def run_sequential(urls: list[str]) -> dict[str, set[str]]:
    """
    Sequential version:
    Fetches, parses, tokenizes, and indexes one URL at a time.
    """
    partial_indexes = []

    for url in urls:
        fetched_url, html = fetch_url(url)

        if not html:
            continue

        text = extract_text(html)
        tokens = tokenize(text)
        partial_index = build_partial_index(fetched_url, tokens)

        partial_indexes.append(partial_index)

    return merge_indexes(partial_indexes)