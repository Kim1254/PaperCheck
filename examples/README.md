# Example reports

Reports produced by PaperCheck with `gpt-5.4`. They are unedited tool output. All verdicts, explanations,
and definitions in them are LLM output and are not verified results.

| Folder | Paper | Contents |
|---|---|---|
| [`permissions_2511.17959/`](permissions_2511.17959/report.md) | Y. Wu, K. Yang, F. Roesner, T. Kohno, N. Zhang, U. Iqbal. "Towards Automating Data Access Permissions in AI Agents." IEEE Symposium on Security and Privacy (S&P), 2026. [arXiv:2511.17959](https://arxiv.org/abs/2511.17959) | Report for Figures 1 to 7 with the figure images and the marked figures. [`ko/`](permissions_2511.17959/ko/report.md) holds a separate run with explanations in Korean. |
| [`agentdojo_2406.13352/`](agentdojo_2406.13352/report.md) | E. Debenedetti et al. "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents." NeurIPS 2024 Datasets and Benchmarks Track. [arXiv:2406.13352](https://arxiv.org/abs/2406.13352) | Report for Figures 1, 2, 6, 7, 8, 9. Text only. |
| [`injecagent_2403.02691/`](injecagent_2403.02691/report.md) | Q. Zhan, Z. Liang, Z. Ying, D. Kang. "InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents." [arXiv:2403.02691](https://arxiv.org/abs/2403.02691) | Report for Figures 1, 2, 3. Text only. |
| `glossary.json` | | The glossary after these three papers. |

## Where to look first

In [`permissions_2511.17959/report.md`](permissions_2511.17959/report.md), go to "Figure 1 (page 6)":

- "How to read it" explains what a point on the cumulative curves means.
- "Where the text points in the figure" shows the marked figure and, for each marker number, the sentence
  and the place it refers to.
- "Where each number in the text comes from" lists every number of the paragraph with its source in the
  figure, including the calculation for derived values.

The English and the Korean report come from separate runs, so their marker numbers and some verdicts
differ. This run-to-run variation is one of the limitations listed in the main README.

## Figures and licenses

The figures in `permissions_2511.17959/` are from Wu et al., arXiv:2511.17959, which is licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Files named `figure_NN_page_P.png` are crops of
the paper's figures; files named `figure_NN_marked.png` are the same crops with markers added by
PaperCheck. The purple highlights on some axis titles are a reader's marks in the PDF copy that was used
and are not part of the original figures.

The other two papers are on arXiv under the arXiv non-exclusive distribution license, which does not grant
reuse, so their figures are not included and the image links in those two reports do not resolve. Running
PaperCheck on the PDFs reproduces the images locally.
