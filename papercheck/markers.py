"""Draw numbered markers on a figure at the places the sentences of the paper refer to.

The model only names what a sentence refers to (see LOCATE_SYSTEM in prompts.py). The position is
worked out here, from the PDF, in this order of trust:

    printed   the text named by the model is found in the PDF text layer inside the figure: exact
    axes      the model's plot coordinates are converted with the positions of the axis tick labels
    estimate  the model's own guess of the position in the image: may be off

"printed" and "axes" markers are drawn solid magenta, "estimate" markers dashed orange.
"""

from __future__ import annotations

import re
from pathlib import Path

import pymupdf

from .pdf import CAPTION_RE, Figure

MAGENTA = (0.85, 0.0, 0.55)
ORANGE = (0.95, 0.45, 0.0)
WHITE = (1, 1, 1)
BADGE_FONT_SIZE = 4.3  # PDF points; the figure is rendered at 2x, so this stays readable


# --------------------------------------------------------------------------- plot units -> page position


def _fit_axis(ticks: list[tuple[float, float]]):
    """Linear map from tick value to page coordinate, or None.

    Takes the line through two ticks that the most ticks agree with. Labels that do not belong to
    this axis (a neighbouring figure caught by the crop, numbers in annotations) fall off the line.
    """
    best, best_count = None, 0
    for i, (v0, p0) in enumerate(ticks):
        for v1, p1 in ticks[i + 1 :]:
            if v0 == v1 or abs(p1 - p0) < 5:
                continue
            slope = (p1 - p0) / (v1 - v0)
            count = sum(abs(p0 + slope * (v - v0) - p) < 1.5 for v, p in ticks)
            if count > best_count:
                best, best_count = (v0, p0, slope), count
    if best is None or best_count < 4:  # too few agreeing ticks: not one linear axis
        return None
    v0, p0, slope = best
    return lambda value: p0 + slope * (value - v0)


def axis_mapping(page: pymupdf.Page, clip: pymupdf.Rect):
    """Map plot units to PDF points from the tick labels, for a single plot with linear numeric axes.

    Tick labels are text in a vector figure, so their positions are exact. Returns None when the
    labels do not form one clean x axis and one clean y axis (several panels, log scale, raster image).
    """
    ticks = []  # (value, x centre, y centre, right edge)
    for x0, y0, x1, y1, word, *_ in page.get_text("words", clip=clip):
        if re.fullmatch(r"-?\d+(\.\d+)?", word):
            ticks.append((float(word), (x0 + x1) / 2, (y0 + y1) / 2, x1))

    def largest_group(key: int) -> list[tuple]:
        """The largest set of labels that share the coordinate at index `key`."""
        best: list[tuple] = []
        for tick in ticks:
            members = [t for t in ticks if abs(t[key] - tick[key]) < 2]
            if len(members) > len(best):
                best = members
        return best

    x_ticks = largest_group(2)  # x tick labels share a baseline (same vertical position)
    y_ticks = largest_group(3)  # y tick labels are right-aligned (same right edge)
    to_x = _fit_axis([(t[0], t[1]) for t in x_ticks])
    to_y = _fit_axis([(t[0], t[2]) for t in y_ticks])
    if not to_x or not to_y:
        return None
    return lambda x, y: (to_x(x), to_y(y))


# --------------------------------------------------------------------------- one target -> one place


def _center(rect: pymupdf.Rect) -> pymupdf.Point:
    return pymupdf.Point((rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2)


def _locate_target(page: pymupdf.Page, clip: pymupdf.Rect, to_page, target: dict):
    """Return (point, box, how) for one target named by the model; point is None if it cannot be placed."""
    # The model's own estimate, as a fraction of the image. Used last, and to choose between
    # several occurrences of the same printed text.
    guess = None
    position = target.get("position")
    if isinstance(position, list) and len(position) == 2:
        try:
            guess = pymupdf.Point(clip.x0 + position[0] * clip.width, clip.y0 + position[1] * clip.height)
        except TypeError:
            guess = None

    # 1. Printed text: search the PDF text layer inside the figure, leaving out the caption.
    printed = str(target.get("printed") or "").strip()
    if printed:
        hits = [r for r in page.search_for(printed, clip=clip) if r.y1 < clip.y1 - 1]
        hits = [r for r in hits if not CAPTION_RE.match(page.get_textbox(r + (-60, 0, 0, 0)).strip())]
        if hits:
            box = min(hits, key=lambda r: abs(_center(r) - guess) if guess else 0)
            return _center(box), box, "printed"

    # 2. Plot coordinates, converted with the axis tick labels.
    data = target.get("data")
    if to_page and isinstance(data, list) and len(data) == 2:
        try:
            point = pymupdf.Point(*to_page(float(data[0]), float(data[1])))
            if clip.contains(point):
                return point, None, "axes"
        except (TypeError, ValueError):
            pass

    # 3. The model's estimate.
    if guess is not None and clip.contains(guess):
        return guess, None, "estimate"
    return None, None, None


def _collect_places(page: pymupdf.Page, clip: pymupdf.Rect, pointers: list[dict]) -> list[dict]:
    """Locate every target and merge sentences that point to the same place into one entry."""
    to_page = axis_mapping(page, clip)
    places: list[dict] = []
    for number, pointer in enumerate(pointers, 1):
        pointer["id"] = number
        for target in pointer["targets"][:2]:  # a comparison has two targets; ignore any more
            point, box, how = _locate_target(page, clip, to_page, target)
            target["located_by"] = how  # reported next to each sentence in the report
            if point is None:
                continue
            same = next((p for p in places if abs(p["point"] - point) < 3 and p["how"] == how), None)
            if same:
                if number not in same["numbers"]:
                    same["numbers"].append(number)
            else:
                places.append({"point": point, "box": box, "how": how, "numbers": [number]})
    return places


# --------------------------------------------------------------------------- drawing


def _draw_places(page: pymupdf.Page, places: list[dict]) -> None:
    """Draw one marker per place: an outline at the place, a badge with the sentence numbers beside it."""
    # Badges must cover neither each other nor the printed values that are being pointed at.
    occupied: list[pymupdf.Rect] = [p["box"] + (-1, -1, 1, 1) for p in places if p["box"] is not None]

    for place in places:
        point, box, how = place["point"], place["box"], place["how"]
        color = MAGENTA if how in ("printed", "axes") else ORANGE
        label = ",".join(str(n) for n in place["numbers"])
        half_width = 1.6 + 1.25 * len(label)

        # Outline at the place, and where the badge goes relative to it.
        if box is not None:  # printed text: box around it, badge to its left
            page.draw_rect(box + (-1, -0.5, 1, 0.5), color=color, width=0.7)
            attach = pymupdf.Point(box.x0 - 1, (box.y0 + box.y1) / 2)
            center = attach + (-3.5 - half_width, 0)
        elif how == "axes":  # exact point in the plot: small solid circle
            page.draw_circle(point, 2.6, color=color, width=0.9)
            attach = point + (1.8, -1.8)
            center = point + (6 + half_width, -8)
        else:  # estimate: larger dashed circle
            page.draw_circle(point, 6, color=color, width=0.8, dashes="[2 2] 0")
            attach = point + (4.2, -4.2)
            center = point + (8 + half_width, -10)

        badge = pymupdf.Rect(center.x - half_width, center.y - 3, center.x + half_width, center.y + 3)
        while any(badge.intersects(other) for other in occupied):
            badge = badge + (0, -6.6, 0, -6.6)  # move up until it is free
        occupied.append(badge)

        page.draw_line(attach, _center(badge), color=color, width=0.5)
        page.draw_rect(badge, color=color, fill=color, width=0.3)
        page.insert_text(pymupdf.Point(badge.x0 + 1.5, badge.y1 - 1.5), label, fontsize=BADGE_FONT_SIZE, color=WHITE)


def mark_figures(pdf_path: Path, figures: list[Figure], pointers_by_figure: dict[int, list[dict]],
                 out_dir: Path, dpi: int) -> None:
    """For each figure with pointers: place them, draw the markers, and save the marked figure image.

    The markers are drawn on an in-memory copy of the page; the PDF file is not modified.
    Sets `fig.marked_path`, `pointer["id"]`, and `target["located_by"]`.
    """
    doc = pymupdf.open(pdf_path)
    for fig in figures:
        pointers = pointers_by_figure.get(fig.number)
        if not pointers:
            continue
        page = doc[fig.page]
        clip = pymupdf.Rect(fig.clip) if fig.clip else page.rect
        _draw_places(page, _collect_places(page, clip, pointers))

        path = out_dir / f"figure_{fig.number:02d}_marked.png"
        page.get_pixmap(dpi=dpi * 2 if fig.clip else dpi, clip=clip + (-2, -6, 2, 0)).save(path)
        fig.marked_path = path
    doc.close()
