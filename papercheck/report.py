"""Write the Markdown report. One function per section; no LLM calls here."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

from .config import VERDICTS
from .llm import LLM
from .pdf import Figure


def cell(text: object) -> str:
    """Make a value safe for a Markdown table cell."""
    return str(text if text is not None else "").replace("|", "\\|").replace("\n", " ")


def recheck_text(item: dict) -> str:
    """Result of the second look at a flagged claim or number, as a suffix for its line."""
    result = item.get("recheck")
    if not result:
        return ""
    label = {
        "conflicts": "CONFIRMED by the second look",
        "agrees": "NOT confirmed by the second look, likely a false alarm",
        "cannot_tell": "second look could not tell",
    }.get(result, result)
    return f" [{label}: {item.get('recheck_note', '')}]"


# --------------------------------------------------------------------------- sections


def _header(pdf_path: Path, llm: LLM | None, keywords: dict | None, citation: str | None) -> list[str]:
    title = (keywords or {}).get("paper_title") or pdf_path.name
    lines = [f"# PaperCheck report: {title}", ""]
    if citation:  # given with --cite: how the paper should be referred to
        lines += [f"Paper: {citation}", ""]
    lines += [f"Source file: {pdf_path.name}", ""]
    if keywords:
        lines += [f"Problem: {keywords.get('problem', '')}", ""]
    if llm:
        lines += [
            f"Model: {llm.model}. LLM calls: {llm.calls}. Tokens: {llm.tokens_in} in, {llm.tokens_out} out. "
            f"Date: {dt.date.today().isoformat()}.",
            "",
            "All verdicts and definitions below are LLM output. They are not independently verified, "
            "except the 'quote found' column, which is a plain string match against the PDF text.",
            "",
        ]
    return lines


def _evidence_section(evidence_map: dict) -> list[str]:
    """Main claims of the paper and the figures that support each."""
    lines = ["## Where the evidence for each main claim is", ""]
    for i, claim in enumerate(evidence_map.get("claims", []), 1):
        found = "" if claim.get("quote_verified") else " (quote NOT found in the opening pages)"
        lines += [f"{i}. {claim.get('claim', '')}", "", f"   Quote: \"{claim.get('quote', '')}\"{found}", ""]
        for evidence in claim.get("evidence", []):
            lines.append(
                f"   - Figure {evidence.get('figure')} ({evidence.get('strength', '?')}): {evidence.get('what', '')}"
            )
        if not claim.get("evidence"):
            lines.append("   - No checked figure supports this claim.")
        if claim.get("gap"):
            lines.append(f"   - Look elsewhere: {claim['gap']}")
        if claim.get("caveat"):
            lines.append(f"   - Caveat from the figure check: {claim['caveat']}")
        lines.append("")
    if evidence_map.get("figures_not_linked"):
        numbers = ", ".join(str(n) for n in evidence_map["figures_not_linked"])
        lines += [f"Figures not linked to any main claim: {numbers}", ""]
    return lines


def _summary_section(figures: list[Figure], checks: dict[int, dict]) -> list[str]:
    """Verdict counts, then the items a reader should look at first."""
    counts = {verdict: 0 for verdict in VERDICTS}
    flagged = []
    for fig in figures:
        for claim in checks.get(fig.number, {}).get("claims", []):
            counts[claim["verdict"]] += 1
            if claim["verdict"] in ("contradicted", "partially_supported"):
                flagged.append((fig, claim))

    lines = ["## Figure claims: summary", "", "| Verdict | Count |", "|---|---|"]
    lines += [f"| {verdict} | {count} |" for verdict, count in counts.items()]

    lines += ["", "### Claims to re-read first", ""]
    for fig, claim in flagged:
        lines.append(
            f"- Figure {fig.number} (page {fig.page + 1}), {claim['verdict']}, "
            f"confidence {claim.get('confidence', '?')}: {claim.get('claim', '')} "
            f"Evidence: {claim.get('evidence', '')}{recheck_text(claim)}"
        )
    if not flagged:
        lines.append("None flagged as contradicted or partially supported.")

    lines += ["", "### Numbers in the text that the figure does not back", ""]
    unbacked = [
        (fig, number)
        for fig in figures
        for number in checks.get(fig.number, {}).get("numbers", [])
        if number["status"] in ("mismatch", "not_in_figure")
    ]
    for fig, number in unbacked:
        lines.append(
            f"- Figure {fig.number} (page {fig.page + 1}), {number.get('value', '')}, {number['status']}: "
            f"{number.get('meaning', '')} {number.get('where', '')}{recheck_text(number)}"
        )
    if not unbacked:
        lines.append("Every number was found in the figure or derived from it.")
    lines.append("")
    return lines


def _markers_block(fig: Figure, check: dict) -> list[str]:
    """The marked figure image and, per marker number, the sentence and what it points to."""
    lines = [
        "Where the text points in the figure:",
        "",
        f"![Figure {fig.number} with markers]({fig.marked_path.name})",
        "",
        "Solid magenta marker: position taken from the PDF (printed text or axis ticks). "
        "Dashed orange marker: the model's estimate, may be off.",
        "",
    ]
    for pointer in check["pointers"]:
        found = [t.get("located_by") for t in pointer.get("targets", []) if t.get("located_by")]
        how = ", ".join(found) if found else "not located"
        lines.append(
            f"- ({pointer.get('id')}) \"{cell(pointer.get('quote'))}\" -> {cell(pointer.get('points_to'))} [{how}]"
        )
    lines.append("")
    return lines


def _figure_section(fig: Figure, check: dict) -> list[str]:
    """Everything about one figure."""
    lines = [
        f"### Figure {fig.number} (page {fig.page + 1})",
        "",
        f"Caption: {fig.caption}",
        "",
        f"Image sent to the model: [{fig.image_path.name}]({fig.image_path.name})",
        "",
        f"What the model sees: {check.get('figure_description', '')} "
        f"(readability: {check.get('readability', '?')})",
        "",
        f"How to read it: {check.get('how_to_read', '')}",
        "",
    ]
    if fig.marked_path and check.get("pointers"):
        lines += _markers_block(fig, check)

    for i, mention in enumerate(fig.mentions, 1):
        lines += [f"Passage {i} (page {mention['page'] + 1}): {mention['text']}", ""]

    lines += ["| Passage | Claim checked | Verdict | Confidence | Evidence |", "|---|---|---|---|---|"]
    for claim in check.get("claims", []):
        lines.append(
            f"| {cell(claim.get('passage'))} | {cell(claim.get('claim'))} | {cell(claim.get('verdict'))} | "
            f"{cell(claim.get('confidence'))} | {cell(claim.get('evidence'))} |"
        )

    if check.get("numbers"):
        lines += [
            "",
            "Where each number in the text comes from:",
            "",
            "| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |",
            "|---|---|---|---|---|---|",
        ]
        for number in check["numbers"]:
            lines.append(
                f"| {cell(number.get('passage'))} | {cell(number.get('value'))} | "
                f"{cell(number.get('meaning'))} | {cell(number.get('status'))} | "
                f"{cell(number.get('where'))} | {cell(number.get('confidence'))} |"
            )
    if check.get("labels"):
        lines += ["", "Labels in the figure:", ""]
        lines += [f"- {cell(label.get('label'))}: {cell(label.get('meaning'))}" for label in check["labels"]]
    if check.get("not_in_text"):
        lines += ["", "Visible in the figure but not stated in the text:", ""]
        lines += [f"- {cell(item)}" for item in check["not_in_text"]]
    if check.get("reader_note"):
        lines += ["", f"Check by eye: {check['reader_note']}"]
    lines.append("")
    return lines


def _terms_section(keywords: dict, comparisons: list[dict]) -> list[str]:
    """Essential terms of this paper, then how they relate to earlier papers in the glossary."""
    lines = [
        "## Essential terms",
        "",
        "| Term | Category | Meaning in this paper | Quote | Page | Quote found |",
        "|---|---|---|---|---|---|",
    ]
    for term in keywords.get("terms", []):
        lines.append(
            f"| {cell(term.get('term'))} | {cell(term.get('category'))} | {cell(term.get('meaning_in_paper'))} | "
            f"{cell(term.get('quote'))} | {cell(term.get('page') or '-')} | "
            f"{'yes' if term.get('quote_verified') else 'NO'} |"
        )
    lines += ["", "## Terms already in your glossary", ""]
    if comparisons:
        lines += ["| Term | Relation to earlier use | Earlier papers | Note |", "|---|---|---|---|"]
        for comparison in comparisons:
            lines.append(
                f"| {cell(comparison.get('term'))} | {cell(comparison.get('relation'))} | "
                f"{cell(', '.join(comparison.get('earlier_papers', [])))} | {cell(comparison.get('note'))} |"
            )
    else:
        lines.append("No term of this paper was in the glossary from earlier papers.")
    lines.append("")
    return lines


# --------------------------------------------------------------------------- whole report


def write_report(out_dir: Path, pdf_path: Path, llm: LLM | None, figures: list[Figure], checks: dict[int, dict],
                 keywords: dict | None, comparisons: list[dict], evidence_map: dict | None = None,
                 citation: str | None = None) -> Path:
    """Assemble the sections in reading order and write `report.md` into `out_dir`."""
    lines = _header(pdf_path, llm, keywords, citation)
    if evidence_map:
        lines += _evidence_section(evidence_map)
    if checks:
        lines += _summary_section(figures, checks)
        lines += ["## Figure claims: details", ""]
        for fig in figures:
            if fig.number in checks:
                lines += _figure_section(fig, checks[fig.number])

    uncited = [fig for fig in figures if not fig.mentions]
    if uncited:
        numbers = ", ".join(str(fig.number) for fig in uncited)
        lines += ["## Figures never cited in the text", "", f"Figure {numbers}: no citing sentence was found.", ""]

    if keywords:
        lines += _terms_section(keywords, comparisons)

    report = out_dir / "report.md"
    report.write_text("\n".join(lines), encoding="utf-8")
    return report
