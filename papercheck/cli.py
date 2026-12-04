"""Command line: run the pipeline on one paper.

    papercheck paper.pdf                      full run
    papercheck paper.pdf --dry-run            extraction only, no LLM calls
    papercheck paper.pdf --figures 1,3        only these figures
    papercheck paper.pdf --lang ko            explanations in Korean

Steps:
    1. pdf.extract          figures, captions, citing passages          (no LLM)
    2. terms                essential terms, glossary update            (LLM)
    3. figures, per figure  check text, re-check flagged items, locate  (LLM, in parallel)
    4. markers              place and draw markers on the figures       (no LLM)
    5. evidence             main claims linked to figures               (LLM)
    6. report               report.md and result.json                   (no LLM)

The OpenAI API key is read from the OPENAI_API_KEY environment variable.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .config import DEFAULT_MODEL, LANGUAGES
from .evidence import map_evidence
from .figures import check_figure, flagged_items, locate_in_figure, recheck_figure
from .llm import LLM
from .markers import mark_figures
from .pdf import Figure, extract, render_pages
from .report import write_report
from .terms import extract_keywords, update_glossary


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="papercheck", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("pdf", type=Path, help="paper PDF with a text layer")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"OpenAI vision model (default {DEFAULT_MODEL})")
    parser.add_argument("--figures", help="comma-separated figure numbers to check (default: all)")
    parser.add_argument("--lang", choices=sorted(LANGUAGES), default="en", help="language of explanations")
    parser.add_argument("--cite", help="citation of the paper, printed at the top of the report")
    parser.add_argument("--out", type=Path, default=Path("out"), help="output directory (default: out)")
    parser.add_argument("--glossary", type=Path, default=Path("glossary/glossary.json"), help="glossary file")
    parser.add_argument("--dpi", type=int, default=170, help="base resolution of images sent to the model")
    parser.add_argument("--workers", type=int, default=4, help="figures checked in parallel (default 4)")
    parser.add_argument("--cache", type=Path, default=Path(".cache"), help="directory for cached LLM answers")
    parser.add_argument("--no-cache", action="store_true", help="always call the LLM")
    parser.add_argument("--no-recheck", action="store_true", help="skip the second look at flagged items")
    parser.add_argument("--no-markers", action="store_true", help="skip marking sentences on the figure")
    parser.add_argument("--skip-figures", action="store_true", help="only extract terms")
    parser.add_argument("--skip-keywords", action="store_true", help="only check figures")
    parser.add_argument("--dry-run", action="store_true", help="show extracted figures and passages; no LLM")
    return parser.parse_args(argv)


def print_extraction(figures: list[Figure]) -> None:
    """--dry-run: show what would be sent to the model."""
    for fig in figures:
        print(f"\nFigure {fig.number}: {fig.caption[:150]}")
        for mention in fig.mentions:
            print(f"   p.{mention['page'] + 1}: {mention['text'][:220]}")


def check_figures(llm: LLM, figures: list[Figure], terms: list[dict], args: argparse.Namespace) -> dict[int, dict]:
    """Run the per-figure LLM steps for all figures, several figures at a time."""

    def run(fig: Figure) -> tuple[Figure, dict | None]:
        try:
            check = check_figure(llm, fig, terms)
            if not args.no_recheck:
                recheck_figure(llm, fig, check, fig.mentions)
            if not args.no_markers:
                check["pointers"] = locate_in_figure(llm, fig, check)
            return fig, check
        except Exception as error:  # keep going: one failed figure should not lose the others
            print(f"  Figure {fig.number} failed: {error}", flush=True)
            return fig, None

    checks: dict[int, dict] = {}
    print(f"Checking {len(figures)} figures, {args.workers} at a time ...", flush=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for fig, check in pool.map(run, figures):
            if check:
                checks[fig.number] = check
                print(f"  Figure {fig.number}: {len(flagged_items(check))} flagged", flush=True)
    return checks


def save_result(path: Path, paper_id: str, llm: LLM, figures: list[Figure], checks: dict[int, dict],
                keywords: dict | None, comparisons: list[dict], evidence_map: dict | None) -> None:
    """Everything the report is built from, as JSON, for later processing."""
    result = {
        "paper": paper_id,
        "model": llm.model,
        "figures": [
            {
                "number": fig.number,
                "page": fig.page + 1,
                "caption": fig.caption,
                "mentions": fig.mentions,
                "check": checks.get(fig.number),
            }
            for fig in figures
        ],
        "keywords": keywords,
        "glossary_comparisons": comparisons,
        "evidence_map": evidence_map,
    }
    path.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    for stream in (sys.stdout, sys.stderr):  # Windows consoles may not default to UTF-8
        stream.reconfigure(encoding="utf-8", errors="replace")
    if not args.pdf.exists():
        sys.exit(f"File not found: {args.pdf}")

    started = time.time()
    paper_id = args.pdf.stem
    out_dir = args.out / paper_id
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Extraction.
    figures, page_body = extract(args.pdf)
    if args.figures:
        wanted = {int(n) for n in args.figures.split(",")}
        figures = [fig for fig in figures if fig.number in wanted]
    print(f"{args.pdf.name}: {len(page_body)} pages, {len(figures)} figures with captions")
    for fig in figures:
        print(f"  Figure {fig.number} on page {fig.page + 1}: {len(fig.mentions)} citing passages")
    if args.dry_run:
        print_extraction(figures)
        return

    llm = LLM(args.model, args.lang, None if args.no_cache else args.cache)

    # 2. Terms come first: their definitions are given to the figure checks, so that axis and
    #    legend labels are explained with the meaning the paper gives them.
    keywords = None
    comparisons: list[dict] = []
    if not args.skip_keywords:
        print("Extracting essential terms ...", flush=True)
        keywords = extract_keywords(llm, page_body)
        comparisons = update_glossary(llm, args.glossary, paper_id, keywords)
    terms = keywords.get("terms", []) if keywords else []

    checks: dict[int, dict] = {}
    evidence_map = None
    if not args.skip_figures:
        cited = [fig for fig in figures if fig.mentions]
        render_pages(args.pdf, cited, out_dir, args.dpi)

        # 3. Per-figure LLM steps.
        checks = check_figures(llm, cited, terms, args)

        # 4. Drawing uses the PDF library, which is not thread-safe: done here, after the parallel part.
        mark_figures(args.pdf, cited, {n: c.get("pointers", []) for n, c in checks.items()}, out_dir, args.dpi)

        # 5. Claims of the paper linked to the checked figures.
        if checks:
            print("Linking the paper's main claims to figures ...", flush=True)
            try:
                evidence_map = map_evidence(llm, page_body, figures, checks)
            except Exception as error:
                print(f"  failed: {error}")

    # 6. Output.
    save_result(out_dir / "result.json", paper_id, llm, figures, checks, keywords, comparisons, evidence_map)
    report = write_report(out_dir, args.pdf, llm, figures, checks, keywords, comparisons, evidence_map, args.cite)
    print(f"Done in {time.time() - started:.0f} s. {llm.calls} LLM calls ({llm.cached} answers from cache), "
          f"{llm.tokens_in} tokens in, {llm.tokens_out} out.")
    print(f"Report: {report}")


if __name__ == "__main__":
    main()
