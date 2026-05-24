def search_index(index: dict[str, set[str]], query: str) -> list[str]:
    """
    Searches the inverted index for one keyword.
    """
    query = query.lower().strip()

    if query not in index:
        return []

    return sorted(index[query])