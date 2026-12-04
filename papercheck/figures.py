"""LLM steps that look at one figure: check the text against it, re-check flagged items, locate sentences."""

from __future__ import annotations

from .config import MAX_POINTERS, NUMBER_STATUSES, VERDICTS
from .llm import LLM
from .pdf import Figure, split_sentences
from .prompts import FIGURE_SYSTEM, LOCATE_SYSTEM, RECHECK_SYSTEM


def check_figure(llm: LLM, fig: Figure, terms: list[dict] | None = None) -> dict:
    """First pass: verdict per statement, source of every number, how to read the figure."""
    passages = "\n".join(f"[{i}] (page {m['page'] + 1}) {m['text']}" for i, m in enumerate(fig.mentions, 1))
    if terms:
        passages += "\n\nTerms as defined in this paper (use these meanings when you explain labels):\n" + "\n".join(
            f"- {t.get('term')}: {t.get('meaning_in_paper')}" for t in terms
        )
    user = (
        f"Figure to inspect: Figure {fig.number} "
        f"({'the attached image is cropped to this figure' if fig.clip else 'on the attached page image'}).\n"
        f"Caption: {fig.caption}\n\n"
        f"Passages citing Figure {fig.number}:\n{passages}\n\n"
        "Check every statement and trace every number in these passages."
    )
    result = llm.json(FIGURE_SYSTEM + llm.language_note, user, fig.image_path)
    for claim in result.get("claims", []):
        if claim.get("verdict") not in VERDICTS:
            claim["verdict"] = "not_verifiable"
    for number in result.get("numbers", []):
        if number.get("status") not in NUMBER_STATUSES:
            number["status"] = "not_in_figure"
    return result


def flagged_items(check: dict) -> list[dict]:
    """Claims and numbers that the first pass reported as conflicting with the figure."""
    items = [c for c in check.get("claims", []) if c.get("verdict") == "contradicted"]
    items += [n for n in check.get("numbers", []) if n.get("status") == "mismatch"]
    return items


def recheck_figure(llm: LLM, fig: Figure, check: dict, passages: list[dict]) -> None:
    """Second, independent look at the flagged items only. The model is not told they were flagged."""
    items = flagged_items(check)
    if not items:
        return
    statements = []
    for i, item in enumerate(items, 1):
        if "verdict" in item:
            statements.append(f"[{i}] {item.get('claim', '')}")
        else:
            index = item.get("passage")
            source = passages[index - 1]["text"] if isinstance(index, int) and 0 < index <= len(passages) else ""
            sentence = next((s for s in split_sentences(source) if str(item.get("value")) in s), "")
            statements.append(f"[{i}] {sentence or item.get('meaning', '')} (check the value {item.get('value')})")
    user = f"Figure {fig.number}. Caption: {fig.caption}\n\nStatements:\n" + "\n".join(statements)
    result = llm.json(RECHECK_SYSTEM + llm.language_note, user, fig.image_path)
    by_id = {entry.get("id"): entry for entry in result.get("items", [])}
    for i, item in enumerate(items, 1):
        entry = by_id.get(i, {})
        item["recheck"] = entry.get("result", "cannot_tell")
        item["recheck_note"] = entry.get("figure_shows", "")


def locate_in_figure(llm: LLM, fig: Figure, check: dict) -> list[dict]:
    """Ask which place of the figure each sentence refers to. Positions are resolved later, in the PDF."""
    passages = "\n".join(f"[{i}] {m['text']}" for i, m in enumerate(fig.mentions, 1))
    user = (
        f"Figure {fig.number}. Caption: {fig.caption}\n\n"
        f"How the figure is read: {check.get('how_to_read', '')}\n\nPassages:\n{passages}"
    )
    pointers = llm.json(LOCATE_SYSTEM + llm.language_note, user, fig.image_path).get("pointers", [])
    return [p for p in pointers if isinstance(p, dict) and p.get("targets")][:MAX_POINTERS]
