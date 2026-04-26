from typing import Optional
import trafilatura


def extract_text_from_url(url: str) -> Optional[str]:
    downloaded = trafilatura.fetch_url(url)

    if downloaded is None:
        return None

    text = trafilatura.extract(
        downloaded,
        include_comments=False,
        include_tables=False,
        favor_precision=True
    )

    return text