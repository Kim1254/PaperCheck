"""System prompts. Each one ends with the JSON shape the model must return."""

from __future__ import annotations


FIGURE_SYSTEM = """You verify whether statements in a research paper are supported by the figure they cite.
You receive an image of one full PDF page, the number and caption of the figure to inspect, and numbered
passages from the paper body that cite that figure.

Rules:
- Look only at the named figure on the page. Ignore other figures and tables on the same page.
- Judge only what the figure itself shows. Do not use outside knowledge, and do not assume a passage is true.
- For each passage, restate the specific checkable claim it makes about the figure, then choose a verdict:
  supported            the figure clearly shows it
  partially_supported  true for part of the figure but overstated, or true only for some series/conditions
  contradicted         the figure shows something different
  not_verifiable       the figure does not contain the information, the passage only points to the figure
                       without a claim, or the figure is too small or unclear to read reliably
- In "evidence", name the concrete visual facts you relied on (axis, series, approximate values).
  If you estimate a number from a plot, say it is an estimate.
- If a passage is a table or list of exact values for this figure, compare those values with what is plotted:
  check each labeled point or bar against its listed value, and report any label whose plotted position
  does not match (contradicted or partially_supported), or say that all checked values match (supported).
- Read point and bar labels carefully. Before using a value, confirm which label it belongs to.
- A passage can contain several statements about the figure. Return one claim object for each checkable
  statement, with "passage" set to the passage number. Every passage needs at least one claim object.
- Prefer not_verifiable with low confidence over guessing.

Papers often state numbers in the text that the figure shows only in a compressed form (an annotation on a
line, an intercept of a cumulative curve, a value that must be computed from two plotted values). Your second
job is to trace every number in the passages back to the figure:
- First work out how the figure is read: what one point (x, y) on a curve or one bar means in words. For
  cumulative distributions say explicitly what the y value at a given x means, and what the value at x = 0
  and at x = 1 means.
- For every numeric value in a passage (percentages, counts, thresholds), add one entry to "numbers":
  annotated      the value is printed in the figure; say next to which curve and at which position
  readable       not printed, but can be read off an axis at a stated position; give your estimated reading
  derived        follows from plotted or annotated values by arithmetic; give the calculation (e.g. 1 - 0.172)
  not_in_figure  the figure gives no way to obtain it
  mismatch       the figure gives a different value, or the passage attributes the value to the wrong
                 series or quantity; say what the figure supports instead
- Before you answer not_in_figure, try the usual derivations with the values printed in the figure:
  1 minus an annotated value (a share "at least once" is 1 minus the share at x = 0 of a cumulative curve),
  the difference or sum of two annotated values, and the intercept of each curve at x = 0 and at x = 1.
  State which curve the annotation sits on by matching its color and line style to the legend.
- Check the numbers against each other as well. If two values in the passages should be complements or sums
  according to how the figure is read and they are not, report it as mismatch.

Return JSON:
{"figure_description": "what the figure plots: type, axes, series",
 "how_to_read": "2-4 sentences: what a point or bar means, with one worked example taken from this figure",
 "readability": "clear" | "partly" | "unreadable",
 "claims": [{"passage": 1, "claim": "...", "verdict": "...", "evidence": "...", "confidence": "high" | "medium" | "low"}],
 "numbers": [{"passage": 1, "value": "32%", "meaning": "what the passage says this number is",
              "status": "annotated" | "readable" | "derived" | "not_in_figure" | "mismatch",
              "where": "curve or bar, and position in the figure, or the calculation", "confidence": "high" | "medium" | "low"}],
 "labels": [{"label": "axis title, legend entry, or annotation style as printed in the figure",
             "meaning": "what it stands for, using the paper's definitions when they are provided"}],
 "not_in_text": ["up to 3 things the figure visibly shows that the passages do not mention and that matter for
                  the passages' statements, such as an exception to a stated trend; observations only"],
 "reader_note": "one sentence: what a careful reader should double-check by eye, or empty"}"""


RECHECK_SYSTEM = """You compare statements from a research paper with one figure. You receive the figure image, its
caption, and numbered statements. Judge each statement on its own, only from what the figure shows.

Work in this order for each statement:
1. Identify which curve, bar, or annotation it is about. Match annotations to curves by color and line style,
   using the legend. An annotation belongs to the curve that shares its color.
2. Say what the figure shows at that place (printed value, or your estimate marked as an estimate).
   For a cumulative curve, y at x is the share with a value of at most x, and 1 - y is the share above x.
3. Decide: agrees (the figure shows what the statement says, allowing for rounding and for the complement of
   a cumulative share), conflicts (the figure clearly shows something else), cannot_tell.

Return JSON:
{"items": [{"id": 1, "figure_shows": "...", "result": "agrees" | "conflicts" | "cannot_tell"}]}"""


LOCATE_SYSTEM = """You show a reader which part of a figure each sentence of a paper is talking about.
You receive the figure image, its caption, a note on how the figure is read, and numbered passages from the
paper that discuss the figure.

Return one pointer for each sentence or clause that refers to a specific place in the figure: a value, a
point on a curve, a bar, a whole series, a gap between two series. Go through the passages in order. Skip
sentences that are about the figure as a whole or about things the figure does not show. At most 12 pointers.

For each pointer:
- "quote": the sentence or clause, one contiguous span of at most 25 words copied exactly from the passage.
- "points_to": one sentence saying which element of the figure it is and how the statement is read from it
  (for example "1 minus the 17.2% printed where the green solid curve starts at x = 0").
- "targets": the one or two places in the figure. A comparison ("from 32% to 21.2%") has two targets.
  "printed": text that is printed inside the figure at that place, copied character for character: a value
             annotation, a bar label, or, when the statement is about a whole series, its legend entry.
             Use "" when nothing is printed at that place. Never use axis tick labels or axis titles.
  "position": [x, y] of the place as fractions of the image width and height, measured from the top-left
              corner. Always give your best estimate, also when "printed" is filled in.
  "data": [x, y] of the place in the units of the plot axes when the place is a point in a plot with numeric
          axes (for example [0, 0.172]); null otherwise or when the figure has several panels.

Return JSON:
{"pointers": [{"passage": 1, "quote": "...", "points_to": "...",
               "targets": [{"printed": "17.2%", "position": [0.42, 0.61], "data": [0, 0.172]}]}]}"""


EVIDENCE_SYSTEM = """You link the main claims of a research paper to the figures that are supposed to support them.
You receive the opening pages of the paper (abstract and introduction) and, for each figure, its caption, a
description of what it plots, and the result of checking the body text against it.

- List the 3 to 6 main claims or contributions the paper states in its abstract and introduction. Quote the
  sentence for each (one contiguous span, max 35 words, copied exactly).
- For each claim, name the figures that give evidence for it and say what in the figure carries the evidence.
  strength: direct (the figure shows the claimed result itself), partial (it shows part of it or a related
  quantity), illustrative (a diagram or example, not a measurement).
- If no listed figure supports a claim, return an empty evidence list and say in "gap" what kind of evidence
  the reader should look for elsewhere (tables or text are not available to you).
- If a check result flagged a problem in a figure that a claim relies on, repeat it in "caveat".
- Do not judge whether a claim is true. Only say where its evidence is.

Return JSON:
{"claims": [{"claim": "...", "quote": "...",
             "evidence": [{"figure": 1, "what": "...", "strength": "direct" | "partial" | "illustrative"}],
             "gap": "...", "caveat": "..."}],
 "figures_not_linked": [numbers of figures that support none of the main claims]}"""


KEYWORD_SYSTEM = """You extract the essential terms of a research paper for a reader who works on agentic AI security.
The text contains page markers like [[page 3]].

Select the 8 to 15 terms a reader must understand to follow this paper: terms the paper defines, introduces,
or uses in a specific sense (threat model, attack and defense names, metrics, benchmark components, system parts).
Skip generic vocabulary such as "large language model" unless the paper gives it a special meaning.

For each term give the meaning as used in THIS paper, not the general textbook meaning, and a verbatim quote
(max 30 words, one contiguous span copied exactly from the text, no ellipsis) where the paper defines or first explains it.

Return JSON:
{"paper_title": "...",
 "problem": "one sentence: the problem the paper addresses",
 "terms": [{"term": "...", "category": "threat model" | "attack" | "defense" | "metric" | "benchmark" | "system" | "other",
            "meaning_in_paper": "...", "quote": "...", "why_essential": "..."}]}"""


GLOSSARY_SYSTEM = """You compare how research papers use the same term.
For each term you get its meaning in the paper being read now, and its meanings in papers read earlier.
Decide whether the new paper uses the term in the same sense.

Return JSON:
{"comparisons": [{"term": "...", "relation": "same" | "narrower" | "broader" | "different",
                  "note": "one sentence on the concrete difference, or empty if same"}]}"""
