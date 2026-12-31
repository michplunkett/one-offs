"""Contains the Google Translate API logic."""

import re

from google.cloud import translate_v2 as translate

from util.constants import ENCODING_STANDARD


KEY_TRANSLATED_TEXT = "translatedText"


def gcloud_translate(src_lang, target_lang, text):
    """Get the Google Translate API client."""
    translate_client = translate.Client()

    if isinstance(text, bytes):
        text = text.decode(ENCODING_STANDARD)

    results = []

    for t in text:
        if t == "":
            results.append("")
            continue

        resp = translate_client.translate(
            t, source_language=src_lang, target_language=target_lang
        )
        if resp[KEY_TRANSLATED_TEXT]:
            translated = (
                resp[KEY_TRANSLATED_TEXT]
                .replace("&#39;", "'")
                .replace("&quot;", '"')
            )
            results.append(re.sub(r"\t+|\n", " ", translated))

    return results
