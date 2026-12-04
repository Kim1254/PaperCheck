"""PaperCheck: connect the text of a research paper to its figures.

Modules, in pipeline order:
    pdf       find figures and the passages that cite them; render figure images   (no LLM)
    terms     essential terms and the cumulative glossary                          (LLM)
    figures   check passages against a figure, re-check flagged items, locate      (LLM)
    markers   place and draw numbered markers on the figure                        (no LLM)
    evidence  link the paper's main claims to figures                              (LLM)
    report    write the Markdown report                                            (no LLM)

Supporting modules: llm (API wrapper with cache), prompts, config, cli.
"""

__version__ = "0.1.0"
