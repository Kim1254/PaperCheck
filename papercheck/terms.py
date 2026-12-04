"""Essential terms of a paper and the glossary that accumulates them across papers."""

from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from .config import MAX_KEYWORD_CHARS
from .llm import LLM
from .pdf import normalize
from .prompts import GLOSSARY_SYSTEM, KEYWORD_SYSTEM


def extract_keywords(llm: LLM, page_body: list[str]) -> dict:
    """One LLM call for the terms; then check without the LLM that each quote is in the PDF."""
    marked = "\n".join(f"[[page {i + 1}]]\n{text}" for i, text in enumerate(page_body))
    result = llm.json(KEYWORD_SYSTEM + llm.language_note, marked[:MAX_KEYWORD_CHARS])
    normalized_pages = [normalize(text) for text in page_body]
    for term in result.get("terms", []):
        # Grounding check without the LLM: does the quote really occur in the PDF text?
        quote = normalize(term.get("quote", ""))
        term["page"] = next((i + 1 for i, text in enumerate(normalized_pages) if quote and quote in text), None)
        term["quote_verified"] = term["page"] is not None
    return result


def term_key(term: str) -> str:
    """Glossary key of a term: lowercase, no parenthetical abbreviation, singular."""
    key = re.sub(r"\s*\([^)]*\)", "", term.lower()).strip()
    key = re.sub(r"[^a-z0-9 ]+", " ", key)
    key = re.sub(r"\s+", " ", key).strip()
    return key[:-1] if key.endswith("s") and not key.endswith("ss") else key


def update_glossary(llm: LLM, glossary_path: Path, paper_id: str, keywords: dict) -> list[dict]:
    """Compare terms already in the glossary (one LLM call if any), then store this paper's terms."""
    glossary = json.loads(glossary_path.read_text(encoding="utf-8")) if glossary_path.exists() else {}
    overlaps = []
    for term in keywords.get("terms", []):
        key = term_key(term["term"])
        earlier = [e for e in glossary.get(key, {}).get("entries", []) if e["paper"] != paper_id]
        if earlier:
            overlaps.append({"term": term["term"], "meaning_now": term["meaning_in_paper"], "earlier": earlier})

    comparisons = []
    if overlaps:
        payload = [
            {
                "term": o["term"],
                "meaning_in_new_paper": o["meaning_now"],
                "meanings_in_earlier_papers": [{"paper": e["paper"], "meaning": e["meaning"]} for e in o["earlier"]],
            }
            for o in overlaps
        ]
        comparisons = llm.json(GLOSSARY_SYSTEM, json.dumps(payload, ensure_ascii=False, indent=1)).get(
            "comparisons", []
        )
        earlier_papers = {o["term"]: sorted({e["paper"] for e in o["earlier"]}) for o in overlaps}
        for comparison in comparisons:
            comparison["earlier_papers"] = earlier_papers.get(comparison.get("term"), [])

    for term in keywords.get("terms", []):
        entry = glossary.setdefault(term_key(term["term"]), {"term": term["term"], "entries": []})
        entry["entries"] = [e for e in entry["entries"] if e["paper"] != paper_id]
        entry["entries"].append(
            {
                "paper": paper_id,
                "title": keywords.get("paper_title", ""),
                "meaning": term["meaning_in_paper"],
                "quote": term.get("quote", ""),
                "quote_verified": term.get("quote_verified", False),
                "page": term.get("page"),
                "added": dt.date.today().isoformat(),
            }
        )
    glossary_path.parent.mkdir(parents=True, exist_ok=True)
    glossary_path.write_text(json.dumps(glossary, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return comparisons
