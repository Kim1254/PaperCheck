"""Link the main claims of the paper (abstract and introduction) to the figures that support them."""

from __future__ import annotations

import json

from .config import MAX_OPENING_CHARS
from .llm import LLM
from .pdf import Figure, normalize
from .prompts import EVIDENCE_SYSTEM


def map_evidence(llm: LLM, page_body: list[str], figures: list[Figure], checks: dict[int, dict]) -> dict:
    """One LLM call: main claims of the opening pages, each linked to the checked figures."""
    opening = "\n".join(page_body[:2])[:MAX_OPENING_CHARS]
    summaries = []
    for fig in figures:
        check = checks.get(fig.number)
        if not check:
            continue
        flagged = [
            f"{c.get('verdict')}: {c.get('claim')}"
            for c in check.get("claims", [])
            if c.get("verdict") in ("contradicted", "partially_supported")
        ] + [
            f"number {n.get('value')} {n.get('status')}: {n.get('where')}"
            for n in check.get("numbers", [])
            if n.get("status") == "mismatch"
        ]
        summaries.append(
            {
                "figure": fig.number,
                "page": fig.page + 1,
                "caption": fig.caption,
                "plots": check.get("figure_description", ""),
                "flagged_by_check": flagged,
            }
        )
    user = f"Opening pages:\n{opening}\n\nFigures:\n{json.dumps(summaries, ensure_ascii=False, indent=1)}"
    result = llm.json(EVIDENCE_SYSTEM + llm.language_note, user)
    normalized = normalize(opening)
    for claim in result.get("claims", []):
        claim["quote_verified"] = bool(claim.get("quote")) and normalize(claim["quote"]) in normalized
    return result
