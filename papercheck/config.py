"""Constants shared by the modules."""

from __future__ import annotations

DEFAULT_MODEL = "gpt-5.4"

# Verdict of one statement checked against a figure, most serious first.
VERDICTS = ("contradicted", "partially_supported", "not_verifiable", "supported")

# How a number stated in the text relates to the figure, most serious first.
NUMBER_STATUSES = ("mismatch", "not_in_figure", "derived", "readable", "annotated")

# Languages for the free-text parts of the report (--lang).
LANGUAGES = {"en": "English", "ko": "Korean"}

# Passage extraction: how much text around a figure citation is sent to the model.
MAX_MENTIONS_PER_FIGURE = 8   # passages per figure
CONTEXT_SENTENCES = 5         # sentences taken after the citing sentence
MAX_PASSAGE_SENTENCES = 16    # upper bound when the same figure keeps being cited

# Term extraction: characters of paper text sent to the model.
MAX_KEYWORD_CHARS = 90_000

# Evidence map: characters of the opening pages (abstract and introduction) sent to the model.
MAX_OPENING_CHARS = 14_000

# Markers: pointers per figure.
MAX_POINTERS = 12
