from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')


def _clean(text):
    """Make text safe for the tokenizer.

    PDF text extraction sometimes produces invalid / surrogate Unicode
    characters (common on code-heavy pages). Those crash the fast tokenizer
    with a cryptic "TextEncodeInput must be Union[...]" error, so we strip
    them by re-encoding to UTF-8 and ignoring bad characters.
    """
    if not isinstance(text, str):
        text = "" if text is None else str(text)
    text = text.encode("utf-8", "ignore").decode("utf-8", "ignore")
    return text if text.strip() else " "


def create_embedding(text):
    return model.encode(_clean(text))
