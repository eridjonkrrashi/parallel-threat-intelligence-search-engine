import requests


def fetch_url(url: str, timeout: int = 10) -> tuple[str, str]:
    """
    Fetches the HTML content of a URL.

    Returns:
        (url, html_content)
    """
    try:
        headers = {
            "User-Agent": "ParallelThreatIntelSearchEngine/1.0"
        }

        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()

        return url, response.text

    except requests.RequestException as error:
        print(f"[ERROR] Failed to fetch {url}: {error}")
        return url, ""