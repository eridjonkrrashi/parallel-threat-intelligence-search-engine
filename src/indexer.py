from collections import defaultdict


def build_partial_index(url: str, tokens: list[str]) -> dict[str, set[str]]:
    """
    Builds an inverted index for one page.

    Example:
        "ransomware" -> {"https://example.com/page1"}
    """
    index = defaultdict(set)

    for token in tokens:
        index[token].add(url)

    return dict(index)


def merge_indexes(indexes: list[dict[str, set[str]]]) -> dict[str, set[str]]:
    """
    Merges multiple partial indexes into one global inverted index.
    """
    merged_index = defaultdict(set)

    for index in indexes:
        for word, urls in index.items():
            merged_index[word].update(urls)

    return dict(merged_index)