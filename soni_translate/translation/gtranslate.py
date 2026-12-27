from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, List, Optional

PRIMARY_ENDPOINT = "https://clients5.google.com/translate_a/t"
FALLBACK_ENDPOINT = "https://translate.googleapis.com/translate_a/single"
POST_CHAR_THRESHOLD = 2000
MAX_CHAR_LIMIT = 5000
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

LANGUAGES = {
    "afrikaans": "af",
    "albanian": "sq",
    "amharic": "am",
    "arabic": "ar",
    "armenian": "hy",
    "assamese": "as",
    "aymara": "ay",
    "azerbaijani": "az",
    "bambara": "bm",
    "basque": "eu",
    "belarusian": "be",
    "bengali": "bn",
    "bhojpuri": "bho",
    "bosnian": "bs",
    "bulgarian": "bg",
    "catalan": "ca",
    "cebuano": "ceb",
    "chichewa": "ny",
    "chinese (simplified)": "zh-CN",
    "chinese (traditional)": "zh-TW",
    "corsican": "co",
    "croatian": "hr",
    "czech": "cs",
    "danish": "da",
    "dhivehi": "dv",
    "dogri": "doi",
    "dutch": "nl",
    "english": "en",
    "esperanto": "eo",
    "estonian": "et",
    "ewe": "ee",
    "filipino": "tl",
    "finnish": "fi",
    "french": "fr",
    "frisian": "fy",
    "galician": "gl",
    "georgian": "ka",
    "german": "de",
    "greek": "el",
    "guarani": "gn",
    "gujarati": "gu",
    "haitian creole": "ht",
    "hausa": "ha",
    "hawaiian": "haw",
    "hebrew": "iw",
    "hindi": "hi",
    "hmong": "hmn",
    "hungarian": "hu",
    "icelandic": "is",
    "igbo": "ig",
    "ilocano": "ilo",
    "indonesian": "id",
    "irish": "ga",
    "italian": "it",
    "japanese": "ja",
    "javanese": "jw",
    "kannada": "kn",
    "kazakh": "kk",
    "khmer": "km",
    "kinyarwanda": "rw",
    "konkani": "gom",
    "korean": "ko",
    "krio": "kri",
    "kurdish (kurmanji)": "ku",
    "kurdish (sorani)": "ckb",
    "kyrgyz": "ky",
    "lao": "lo",
    "latin": "la",
    "latvian": "lv",
    "lingala": "ln",
    "lithuanian": "lt",
    "luganda": "lg",
    "luxembourgish": "lb",
    "macedonian": "mk",
    "maithili": "mai",
    "malagasy": "mg",
    "malay": "ms",
    "malayalam": "ml",
    "maltese": "mt",
    "maori": "mi",
    "marathi": "mr",
    "meiteilon (manipuri)": "mni-Mtei",
    "mizo": "lus",
    "mongolian": "mn",
    "myanmar": "my",
    "nepali": "ne",
    "norwegian": "no",
    "odia (oriya)": "or",
    "oromo": "om",
    "pashto": "ps",
    "persian": "fa",
    "polish": "pl",
    "portuguese": "pt",
    "punjabi": "pa",
    "quechua": "qu",
    "romanian": "ro",
    "russian": "ru",
    "samoan": "sm",
    "sanskrit": "sa",
    "scots gaelic": "gd",
    "sepedi": "nso",
    "serbian": "sr",
    "sesotho": "st",
    "shona": "sn",
    "sindhi": "sd",
    "sinhala": "si",
    "slovak": "sk",
    "slovenian": "sl",
    "somali": "so",
    "spanish": "es",
    "sundanese": "su",
    "swahili": "sw",
    "swedish": "sv",
    "tajik": "tg",
    "tamil": "ta",
    "tatar": "tt",
    "telugu": "te",
    "thai": "th",
    "tigrinya": "ti",
    "tsonga": "ts",
    "turkish": "tr",
    "turkmen": "tk",
    "twi": "ak",
    "ukrainian": "uk",
    "urdu": "ur",
    "uyghur": "ug",
    "uzbek": "uz",
    "vietnamese": "vi",
    "welsh": "cy",
    "xhosa": "xh",
    "yiddish": "yi",
    "yoruba": "yo",
    "zulu": "zu",
}

_CODES_BY_LOWER = {code.lower(): code for code in LANGUAGES.values()}


def _normalize_lang(value: str) -> str:
    """Resolve 'auto', a language name, or an ISO/Google language code."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Unsupported language: {value!r}")

    key = value.strip().lower()
    if key == "auto":
        return "auto"
    if key in LANGUAGES:
        return LANGUAGES[key]
    if key in _CODES_BY_LOWER:
        return _CODES_BY_LOWER[key]
    raise ValueError(f"Unsupported language: {value!r}")


def _extract_text(payload: Any) -> Optional[str]:
    """Read translated text from the JSON structures returned by Google."""
    if not isinstance(payload, list) or not payload:
        return None

    # Flat string list: ["Hola", " ", "mundo"]
    if all(isinstance(entry, str) for entry in payload):
        return "".join(payload)

    first = payload[0]
    if not isinstance(first, list) or not first:
        return None

    # Auto-detect response: [["Hola mundo", "en"]]
    if isinstance(first[0], str):
        return first[0]

    # Segmented response: [[["Hola ", "Hello "], ["mundo", "world"]], ...]
    if isinstance(first[0], list):
        chunks = [
            segment[0]
            for segment in first
            if isinstance(segment, list) and segment and isinstance(segment[0], str)
        ]
        return "".join(chunks) if chunks else None

    return None


def _request_translation(
    endpoint: str,
    source: str,
    target: str,
    text: str,
    timeout: float,
    max_retries: int,
) -> str:
    """Send a translation request (GET or POST) with exponential backoff."""
    query = {
        "client": "dict-chrome-ex",
        "sl": source,
        "tl": target,
    }
    if endpoint.endswith("/single"):
        query["dt"] = "t"

    headers = {"User-Agent": DEFAULT_USER_AGENT}
    if len(text) > POST_CHAR_THRESHOLD:
        url = f"{endpoint}?{urllib.parse.urlencode(query)}"
        body = urllib.parse.urlencode({"q": text}).encode("utf-8")
        headers["Content-Type"] = "application/x-www-form-urlencoded"
        method = "POST"
    else:
        query["q"] = text
        url = f"{endpoint}?{urllib.parse.urlencode(query)}"
        body = None
        method = "GET"

    last_error: Optional[Exception] = None
    for attempt in range(max_retries + 1):
        request = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
                translated = _extract_text(payload)
                if translated is not None:
                    return translated
                raise ValueError(f"Unexpected response format: {payload!r}")
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
            if isinstance(exc, urllib.error.HTTPError) and exc.code not in RETRYABLE_STATUS_CODES:
                raise
            last_error = exc
            if attempt < max_retries:
                time.sleep(2 ** attempt)

    raise RuntimeError(f"Translation failed after {max_retries + 1} attempts: {last_error}")


class GoogleTranslator:
    """Minimal Google Translate client using only the Python standard library."""

    def __init__(
        self,
        source: str = "auto",
        target: str = "en",
        timeout: float = 10.0,
        max_retries: int = 3,
    ) -> None:
        self.source = _normalize_lang(source)
        self.target = _normalize_lang(target)
        self.timeout = timeout
        self.max_retries = max_retries

    def __enter__(self) -> GoogleTranslator:
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        return None

    def translate(self, text: str) -> str:
        """Translate a single string shorter than 5000 characters."""
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if len(text) >= MAX_CHAR_LIMIT:
            raise ValueError(f"text must be fewer than {MAX_CHAR_LIMIT} characters")

        cleaned = text.strip()
        if not cleaned or self.source == self.target:
            return cleaned

        try:
            return _request_translation(
                PRIMARY_ENDPOINT, self.source, self.target, cleaned, self.timeout, self.max_retries
            )
        except Exception:
            return _request_translation(
                FALLBACK_ENDPOINT, self.source, self.target, cleaned, self.timeout, self.max_retries
            )

    def translate_batch(self, texts: List[str]) -> List[str]:
        """Translate a list of strings sequentially."""
        return [self.translate(item) for item in texts]


if __name__ == "__main__":
    with GoogleTranslator(source="en", target="es") as translator:
        print(translator.translate("Hello world!"))
        print(translator.translate_batch(["Good morning", "Thank you"]))
