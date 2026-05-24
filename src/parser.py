import re
from bs4 import BeautifulSoup


STOP_WORDS = {
    "the", "and", "or", "to", "of", "in", "a", "an", "for", "on", "with",
    "as", "by", "is", "are", "was", "were", "be", "this", "that", "from",
    "at", "it", "its", "their", "you", "your", "we", "our", "they"
}


def extract_text(html: str) -> str:
    """
    Extracts visible text from HTML.
    """
    soup = BeautifulSoup(html, "lxml")

    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    return soup.get_text(separator=" ", strip=True)


def tokenize(text: str) -> list[str]:
    """
    Converts raw text into cleaned searchable tokens.
    """
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9\-]+", text.lower())

    return [
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    ]