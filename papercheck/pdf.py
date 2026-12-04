"""Read the PDF: find figures, the passages that cite them, and render figure images.

No LLM is involved here. Everything is rule-based on the PDF text layer (PyMuPDF).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf

from .config import CONTEXT_SENTENCES, MAX_MENTIONS_PER_FIGURE, MAX_PASSAGE_SENTENCES

# A caption block starts with "Figure 3:", "Fig. 3.", or "Figure 3 |".
CAPTION_RE = re.compile(r"^\s*(?:Figure|Fig\.?)\s*(\d+)\s*[:.|]", re.IGNORECASE)
# A citation in running text: "Figure 3", "Fig. 3", "Figures 3", also "Figure 3a".
MENTION_RE = re.compile(r"\b(?:Figures?|Figs?\.?)\s*(\d+)", re.IGNORECASE)


@dataclass
class Figure:
    """One figure of the paper, with what later steps add to it."""
    number: int
    page: int  # 0-based
    caption: str
    mentions: list[dict] = field(default_factory=list)  # {"page": int, "text": str}
    clip: tuple[float, float, float, float] | None = None  # figure region on the page, in PDF points
    marked_path: Path | None = None  # figure image with numbered markers drawn on it
    image_path: Path | None = None


def clean(text: str) -> str:
    """Join the lines of a text block: undo hyphenation at line ends, collapse whitespace."""
    text = text.replace("-\n", "").replace("\n", " ")
    return re.sub(r"\s+", " ", text).strip()


def split_sentences(text: str) -> list[str]:
    """Split running text into sentences without breaking at 'Fig.', 'et al.', 'e.g.'."""
    # Protect abbreviations whose period is not a sentence end.
    protected = re.sub(r"\b(Fig|Figs|Tab|Sec|Eq|al|vs|etc|e\.g|i\.e|cf|resp|App)\.", r"\1<DOT>", text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", protected)
    return [p.replace("<DOT>", ".").strip() for p in parts if p.strip()]


def normalize(text: str) -> str:
    """Lowercase letters and digits only, for comparing quotes with PDF text."""
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def is_running_text(text: str) -> bool:
    """True for a paragraph; False for axis ticks, legends, and labels inside figures."""
    letters = sum(ch.isalpha() or ch.isspace() for ch in text)
    return len(text) >= 80 and letters / len(text) > 0.8


def figure_region(page_rect, caption_box, other_boxes) -> tuple[float, float, float, float] | None:
    """Region of a figure: from the nearest running-text block above the caption down to the caption."""
    x0, y0, x1, y1 = caption_box
    top = page_rect.y0 + 30
    for bx0, by0, bx1, by1 in other_boxes:
        overlaps = min(x1, bx1) - max(x0, bx0) > 0.3 * (x1 - x0)
        if overlaps and by1 <= y0 + 2:
            top = max(top, by1)
    if y0 - top < 50:  # no room above the caption: the figure is not where we expect it
        return None
    return (max(page_rect.x0, x0 - 12), top, min(page_rect.x1, x1 + 12), y1 + 4)


def extract(pdf_path: Path) -> tuple[list[Figure], list[str]]:
    """Return figures (with captions and the sentences that mention them) and per-page body text."""
    doc = pymupdf.open(pdf_path)
    figures: dict[int, Figure] = {}
    page_body: list[str] = []
    body_blocks: list[tuple[int, str]] = []

    for page_index, page in enumerate(doc):
        texts = []
        captions = []
        paragraphs = []  # bounding boxes of running-text blocks, used to find where a figure starts
        for block in page.get_text("blocks"):
            if block[6] != 0:  # not a text block
                continue
            text = clean(block[4])
            if not text:
                continue
            match = CAPTION_RE.match(text)
            if match:
                number = int(match.group(1))
                if number not in figures:
                    figures[number] = Figure(number, page_index, text)
                    captions.append((figures[number], block[:4]))
            elif is_running_text(text):
                body_blocks.append((page_index, text))
                paragraphs.append(block[:4])
            # Short or mostly numeric blocks are axis ticks, legends, and labels inside figures.
            texts.append(text)
        page_body.append("\n".join(texts))
        for fig, box in captions:
            fig.clip = figure_region(page.rect, box, paragraphs + [b for f, b in captions if f is not fig])

    # Join the blocks of a page first: a paragraph is often split into several blocks.
    for page_index in range(len(page_body)):
        text = " ".join(t for p, t in body_blocks if p == page_index)
        sentences = split_sentences(text)
        for i, sentence in enumerate(sentences):
            numbers = {int(n) for n in MENTION_RE.findall(sentence)}
            if not numbers:
                continue
            # The numbers read from a figure usually come in the sentences after the one that cites it,
            # so take the following sentences too, up to the next sentence that cites a different figure.
            window = [sentence]
            remaining = CONTEXT_SENTENCES
            for following in sentences[i + 1 : i + 1 + MAX_PASSAGE_SENTENCES]:
                others = {int(n) for n in MENTION_RE.findall(following)}
                if others and not others & numbers:
                    break
                if others:  # the same figure is cited again: the discussion continues
                    remaining = CONTEXT_SENTENCES + 1
                remaining -= 1
                if remaining < 0:
                    break
                window.append(following)
            context = " ".join(window)
            for number in numbers:
                fig = figures.get(number)
                if fig and len(fig.mentions) < MAX_MENTIONS_PER_FIGURE:
                    # Skip a citing sentence that is already inside the previous passage.
                    if all(sentence not in m["text"] for m in fig.mentions):
                        fig.mentions.append({"page": page_index, "text": context})

    doc.close()
    return [figures[n] for n in sorted(figures)], page_body


def render_pages(pdf_path: Path, figures: list[Figure], out_dir: Path, dpi: int) -> None:
    """Save an image of each figure (cropped to the figure, or the whole page) and set `image_path`."""
    doc = pymupdf.open(pdf_path)
    for fig in figures:
        path = out_dir / f"figure_{fig.number:02d}_page_{fig.page + 1}.png"
        if fig.clip:  # cropped figure, rendered larger so that small labels stay readable
            doc[fig.page].get_pixmap(dpi=dpi * 2, clip=pymupdf.Rect(fig.clip)).save(path)
        else:  # fall back to the whole page
            doc[fig.page].get_pixmap(dpi=dpi).save(path)
        fig.image_path = path
    doc.close()
