# PaperCheck

Most LLM tools for papers summarize: they shorten the text so that a reader can judge a paper quickly.
PaperCheck does the opposite job. It does not shorten anything. It takes the figures of a paper, which a
summary skips, and connects them to the text: how each figure is read, which sentences rely on it, where
each number in those sentences comes from in the figure, and which of the paper's main claims the figure
is evidence for.

Given a paper PDF, it produces one report with:

1. **How to read each figure.** What a point or bar means, with a worked example from the figure, and the
   meaning of each axis title and legend entry, using the paper's own definitions.
2. **Text checked against the figure.** It finds every passage that cites a figure, sends it with the
   cropped figure image to a vision LLM, and gets a verdict per statement: `supported`,
   `partially_supported`, `contradicted`, or `not_verifiable`, with the visual evidence used.
3. **The source of every number.** Each number in those passages is traced back to the figure: printed in
   the figure (`annotated`), read off an axis (`readable`), computed from plotted values with the
   calculation shown (`derived`), absent (`not_in_figure`), or in conflict with the figure (`mismatch`).
   This is for figures that show the paper's numbers only in a compressed form, such as an intercept of a
   cumulative distribution.
4. **Markers on the figure.** Each sentence that refers to a place in the figure gets a number, and the
   same number is drawn on the figure image at that place. The model only says what the sentence refers
   to (a printed annotation such as "17.2%", or a point in plot units such as x = 0.9, y = 0.65). The
   position comes from the PDF: printed text is found in the PDF text layer, and plot units are converted
   with the positions of the axis tick labels. Where neither works, the model's own estimate is drawn
   with a dashed orange marker so that it is not mistaken for an exact one.
5. **A second look at flagged items.** Statements and numbers reported as conflicting with the figure are
   checked once more in a separate call that is not told they were flagged. The report says which ones
   were confirmed.
6. **What the figure shows that the text does not say**, such as an exception to a stated trend.
7. **Where the evidence for each main claim is.** The claims of the abstract and introduction are linked
   to the figures that support them, with the strength of the link and what is missing.
8. **Essential terms and a cumulative glossary.** Terms with the meaning used in this paper and a verbatim
   quote, stored in a local glossary file. When a later paper uses a term already in the glossary, the
   tool reports whether it is used in the same, a narrower, a broader, or a different sense.

It was built for reading agentic AI security papers, where results are reported as attack-success-rate
plots and distributions, and where papers reuse the same words for different threat models. It works on
any paper PDF with numbered figure captions.

## How it works

```
paper.pdf
  │  PyMuPDF: text blocks per page
  ├─ captions   "Figure N: ..."            -> figure number, page
  ├─ body text  sentences citing Figure N  -> citing passages (+ the following sentence)
  │
  ├─ per figure: cropped figure image + caption + passages -> vision LLM
  │                -> verdict per statement, source of every number, how to read the figure
  ├─ flagged items only            -> LLM again, not told they were flagged -> confirmed or not
  ├─ sentence -> place in figure   -> LLM names printed text or plot coordinates;
  │                                   code finds the position in the PDF and draws numbered markers
  ├─ opening pages + figure results -> LLM -> main claims linked to supporting figures
  ├─ full text  -> LLM -> essential terms with quotes
  │                └─ plain string match of each quote against the PDF text ("quote found")
  └─ glossary.json: terms that appeared in earlier papers -> LLM -> same / narrower / broader / different
        │
        └─ out/<paper>/report.md, result.json, page images
```

The LLM does the parts that cannot be done with rules: reading a plot and deciding whether a sentence
about it holds, selecting which terms matter, and comparing meanings across papers. Extraction, the quote
check, and the glossary storage are ordinary code.

## Code layout

```
papercheck/
  cli.py       command line and the order of the steps
  pdf.py       find figures and citing passages, render figure images      (no LLM)
  terms.py     essential terms and the cumulative glossary                 (LLM)
  figures.py   check passages against a figure, re-check, locate sentences (LLM)
  markers.py   place and draw numbered markers on the figure               (no LLM)
  evidence.py  link the paper's main claims to figures                     (LLM)
  report.py    write the Markdown report                                   (no LLM)
  llm.py       OpenAI wrapper: JSON answers, disk cache, usage counters
  prompts.py   system prompts
  config.py    constants
examples/      sample reports produced by the tool
```

## Setup

Requires Python 3.10+ and an OpenAI API key with access to a vision model.

```bash
git clone https://github.com/Kim1254/PaperCheck.git
cd PaperCheck
python -m venv .venv
# Windows:  .venv\Scripts\activate        macOS/Linux:  source .venv/bin/activate
pip install -e .          # installs the `papercheck` command
```

Set the key as an environment variable. Do not put it in a file inside the repository.

```bash
# macOS/Linux
export OPENAI_API_KEY=sk-...
# Windows PowerShell
$env:OPENAI_API_KEY = "sk-..."
```

## Usage

Get a sample paper. The main example in this repository is Wu et al., "Towards Automating Data Access
Permissions in AI Agents" (IEEE S&P 2026, [arXiv:2511.17959](https://arxiv.org/abs/2511.17959)):

```bash
mkdir papers
curl -L -o papers/permissions_2511.17959.pdf https://arxiv.org/pdf/2511.17959
```

Check what the tool extracts, without calling the LLM:

```bash
papercheck papers/permissions_2511.17959.pdf --dry-run
```

Run the full check on selected figures, or on all figures:

```bash
papercheck papers/permissions_2511.17959.pdf --figures 1,2,3,4,5,6,7
papercheck papers/permissions_2511.17959.pdf
```

Run further papers to build the glossary, for example AgentDojo
([arXiv:2406.13352](https://arxiv.org/abs/2406.13352)):

```bash
curl -L -o papers/agentdojo_2406.13352.pdf https://arxiv.org/pdf/2406.13352
papercheck papers/agentdojo_2406.13352.pdf
```

`python -m papercheck paper.pdf` works as well. Add `--lang ko` for explanations in Korean, and
`--cite "authors, title, venue, URL"` to print the paper's citation at the top of the report.

Output is written to `out/<pdf name>/`: `report.md`, `result.json`, the image of each figure that was sent
to the model, and `figure_NN_marked.png` with the markers. Open `report.md` in a Markdown preview to see
the marked figures next to the sentences. The glossary is kept in `glossary/glossary.json`.

| Option | Meaning |
|---|---|
| `--model NAME` | OpenAI vision model. Default `gpt-5.4`. |
| `--lang en\|ko` | Language of the explanations. Default `en`. |
| `--cite TEXT` | Citation of the paper, printed at the top of the report. |
| `--figures 1,3` | Check only these figure numbers. |
| `--dry-run` | Show extracted figures and citing passages. No LLM call. |
| `--workers N` | Figures checked in parallel. Default 4. |
| `--no-cache` | Always call the LLM. By default answers are cached in `.cache/`, so a re-run is free. |
| `--no-recheck` | Skip the second look at flagged items. |
| `--no-markers` | Skip marking sentences on the figure. |
| `--skip-figures` / `--skip-keywords` | Run only one of the two functions. |
| `--dpi N` | Base resolution of the image sent to the model. Default 170 (cropped figures use twice this). |
| `--out DIR`, `--glossary FILE` | Output locations. |

## Example output

Output for Figure 1 of Wu et al., "Towards Automating Data Access Permissions in AI Agents" (IEEE S&P 2026).
The paragraph that describes this figure states seven numbers; the figure prints four of them.

![Figure 1 of Wu et al. with PaperCheck markers](examples/permissions_2511.17959/figure_01_marked.png)

*Figure from Wu et al., [arXiv:2511.17959](https://arxiv.org/abs/2511.17959), licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The magenta boxes and numbers were added by
PaperCheck; the purple highlights on the axis titles are a reader's marks in the PDF copy that was used.*

Each number on the figure refers to a sentence of the paper. From the report:

```
- (2) "82.8% and 68.0% of participants let AI agents to automatically share and not share data at least
      once, respectively." -> These are read as 1 minus the y-values at x = 0 on the solid green 'Always
      share' and solid red 'Never share' curves, using the printed 17.2% and 32%. [printed, printed]
- (4) "the number of participants who never express never share permission decision decreases from 32%"
      -> The 32% printed on the horizontal red guide marking the solid red 'Never share' curve at x = 0.
      [printed]
- (5) "to 21.2%" -> The 21.2% printed on the lower red guide marking the dotted dark-red 'Never share
      (false)' curve at x = 0. [printed]
```

`[printed]` means the marker position was taken from the PDF text layer.

Full reports are in [`examples/`](examples/): the paper above in English and Korean with all marked
figures, and text-only reports for two further papers. See [`examples/README.md`](examples/README.md).

A run on this 19-page paper with 7 figures used 19 LLM calls, about 69,000 input and 23,000 output
tokens, and took about two minutes. A second run is answered from the cache in a few seconds.

On Figure 1, `gpt-5.4` derives 82.8% as 1 - 17.2% (the annotated intercept of a cumulative curve), while
`gpt-5.4-mini` reported the same number as not in the figure. This is why the default model is `gpt-5.4`.

## Limitations

- **It is made for data plots.** The parts that matter most (tracing numbers, exact markers) need a plot
  with axes, such as a line chart, a cumulative distribution, or a bar chart. It has not been evaluated on
  diagrams or other schematic figures, and it does not read tables.
- **Verdicts are LLM output, not verified results.** The model misreads plots. In one test run it attached
  the coordinates of one labeled point to a different label and still answered `supported` with high
  confidence. Use the verdicts to decide where to look, then look.
- **Results vary between runs.** The same figure and sentence can be flagged in one run and not in the next.
- **It raises false alarms.** In one run it marked a correct sentence as `contradicted` because it attached
  an annotation to the wrong curve.
- **Exact markers need a vector figure with one plot.** For raster figures and multi-panel figures the
  marker positions are the model's estimates, and in testing these were visibly off.
- **The second look uses the same model**, so it can repeat the same misreading.
- **Figure cropping is a heuristic** (the area between the caption and the nearest paragraph above it).
  When it fails, the whole page is sent and small plots are harder to read.
- **Small models are not enough** for figures whose numbers must be derived rather than read.
- **Figures only.** Tables are not checked, except when a table is cited next to a figure reference.
- **Caption detection is rule-based.** It expects captions that start with "Figure N:" or "Fig. N.".
  Scanned PDFs without a text layer do not work.
- **Citing passages are cut by sentence rules** and sometimes include footnote or header text.
- **Glossary matching is by normalized string.** A term is matched across papers only when the wording is
  the same, so synonyms and abbreviations are missed. In the last run on the three sample papers no shared
  term was matched, because each paper wrote its terms differently.

## Acknowledgements

- [PyMuPDF](https://pymupdf.readthedocs.io/) for PDF text extraction and rendering.
- OpenAI API (`gpt-5.4`, `gpt-5.4-mini`) for figure checking and term extraction.
- The code was written with the help of an AI coding assistant (Claude Code).
- Sample papers:
  - Y. Wu, K. Yang, F. Roesner, T. Kohno, N. Zhang, U. Iqbal. "Towards Automating Data Access Permissions
    in AI Agents." IEEE Symposium on Security and Privacy (S&P), 2026.
    [arXiv:2511.17959](https://arxiv.org/abs/2511.17959). Licensed CC BY 4.0; its figures are reproduced in
    `examples/` with markers added.
  - E. Debenedetti et al. "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and
    Defenses for LLM Agents." NeurIPS 2024 Datasets and Benchmarks Track.
    [arXiv:2406.13352](https://arxiv.org/abs/2406.13352).
  - Q. Zhan, Z. Liang, Z. Ying, D. Kang. "InjecAgent: Benchmarking Indirect Prompt Injections in
    Tool-Integrated Large Language Model Agents." [arXiv:2403.02691](https://arxiv.org/abs/2403.02691).

  The PDFs are not redistributed in this repository. Figures of the last two papers are not included,
  because their arXiv license does not grant reuse.
