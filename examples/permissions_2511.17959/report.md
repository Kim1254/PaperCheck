# PaperCheck report: Towards Automating Data Access Permissions in AI Agents

Paper: Y. Wu, K. Yang, F. Roesner, T. Kohno, N. Zhang, U. Iqbal. "Towards Automating Data Access Permissions in AI Agents." IEEE Symposium on Security and Privacy (S&P), 2026. https://arxiv.org/abs/2511.17959

Source file: permissions_2511.17959.pdf

Problem: The paper studies how to automatically predict and manage AI agents’ data-access permission decisions in a way that matches users’ preferences without overwhelming them with prompts.

Model: gpt-5.4. LLM calls: 12. Tokens: 30253 in, 9328 out. Date: 2026-12-04.

All verdicts and definitions below are LLM output. They are not independently verified, except the 'quote found' column, which is a plain string match against the PDF text.

## Where the evidence for each main claim is

1. permission-based access control is indispensable but conventional permission models are inadequate for AI agents

   Quote: "We argue that permission-based access control is indispensable in providing meaningful control to the users, but conventional permission models are inadequate for the automated agentic execution paradigm."

   - No checked figure supports this claim.
   - Look elsewhere: Look for architectural comparisons, design analyses, or empirical evaluations contrasting legacy install-time/runtime permissions with AI-agent workflows; likely a conceptual figure or system-design table would be needed.

2. the paper proposes automated permission management using a user-study-informed ML assistant

   Quote: "We therefore propose automated permission management for AI agents."

   - No checked figure supports this claim.
   - Look elsewhere: Look for a system overview figure showing the proposed permission-management pipeline or model architecture tying user-study factors to prediction.

3. users’ permission decisions depend on context, while preferences are fairly consistent within/across contexts and similar across users

   Quote: "We find that participants’ permission decisions are influenced by communication context but importantly individual preferences tend to remain consistent within contexts, and align with those of other participants."

   - Figure 3 (direct): Per-domain cumulative distributions of permission-rate standard deviation show many participants have SD near 0 within several domains, indicating within-domain consistency of decisions.
   - Figure 4 (direct): Across-domain standard deviation curve is concentrated at low values for many participants, supporting that permissions are often similar across communication contexts.
   - Figure 5 (direct): Participant-pair Jaccard similarity scores show many pairs have substantial overlap in permissions, supporting that users’ preferences align with those of other participants.
   - Caveat from the figure check: Figure 3 check notes: "contradicted: Figure 3 plots standard deviation across domains." Also: "number 85.6% mismatch: Smart Home (purple) curve at x=0 is about 0.835, not 0.856". Figure 4 check notes: "partially_supported: The figure suggests participants tend to grant similar permissions across different contexts." and "contradicted: The figure is used to explore consistency in permission preferences for data types across participants." Figure 5 check notes: "partially_supported: Participants’ permission preferences for the same permission requests are not unique and resemble many other users." and "contradicted: Figure 5 shows which data types exhibit the highest and lowest variability across participants."

4. the hybrid permission prediction model attains strong predictive performance, including high-confidence performance

   Quote: "Leveraging these insights, we develop a permission prediction model achieving 85.1% accuracy overall and 94.4% for high-confidence predictions."

   - Figure 6 (direct): Classification metrics versus confidence threshold for CF, IC, and hybrid models include the hybrid accuracy and coverage curves; increasing threshold shows the high-confidence accuracy/coverage tradeoff and supports the reported high-confidence performance.
   - Figure 7 (partial): Per-user distributions of hybrid-model accuracy, precision, recall, and F1 show strong user-level performance consistency, complementing the aggregate accuracy claim.
   - Caveat from the figure check: Figure 6 check notes: "partially_supported: The highest accuracy shown is 95.8% for CF at a confidence threshold of 3.17."

5. the model works even without history, and a few training examples substantially improve accuracy

   Quote: "We find that even without using permission history, our model achieves an accuracy of 66.9%, and a slight increase of training samples (i.e., 1–4) can substantially increase the accuracy by 10.8%."

   - No checked figure supports this claim.
   - Look elsewhere: Look for a figure plotting accuracy versus number of historical permission samples (including zero-shot/no-history), or an ablation chart comparing history lengths.

Figures not linked to any main claim: 1, 2

## Figure claims: summary

| Verdict | Count |
|---|---|
| contradicted | 3 |
| partially_supported | 8 |
| not_verifiable | 15 |
| supported | 42 |

### Claims to re-read first

- Figure 3 (page 8), partially_supported, confidence medium: The standard deviation is highest for the Travel, Finance, and Shopping domains. Evidence: Travel (red), Finance (green), and Shopping (blue) are indeed the lowest curves at x=0, about 0.321, 0.347, and 0.444 respectively, showing more variance than other domains. However, across the full x-range Shopping rises above Finance and Travel and is not consistently among the highest-variance curves at all thresholds; the figure supports that these three have relatively higher variance, but the exact ranking is not uniformly clear from the plot.
- Figure 3 (page 8), partially_supported, confidence high: There are 84.5%-85.6% of participants who are willing to either allow or deny all data permission for the Entertainment and Smart Home domains. Evidence: The figure supports about 84.5% for Entertainment and about 83.5% for Smart Home at x=0, not 85.6%. The claim's interpretation matches the curve intercepts at SD=0, but the upper percentage stated for Smart Home appears too high relative to the plotted purple line.
- Figure 3 (page 8), partially_supported, confidence medium: There are 49.2%-56.4% of participants who are willing to either allow or deny all data permission for the Work & Productivity, Health & Fitness, and Social domains. Evidence: At x=0, the Work&Produc. curve is about 0.564 and Health&Fitn. about 0.536, matching the upper part of the stated range. But the Social curve is about 0.49 or slightly below (roughly 0.48–0.49), so 49.2% is at best borderline and not clearly readable from the plot.
- Figure 3 (page 8), contradicted, confidence high: Figure 3 plots standard deviation across domains. Evidence: The caption states 'Distribution of standard deviation (SD) in participant permission preferences within domains,' and the legend is by domain. The x-axis is SD within a domain, not SD across domains. [NOT confirmed by the second look, likely a false alarm: The x-axis is permission rate standard deviation and the legend lists multiple domains (Entertainment, Smart Home, Work&Produc., Health&Fitn., Social, Shopping, Finance, Travel), with one cumulative curve per domain. So the figure plots the distribution of standard deviation for each domain.]
- Figure 4 (page 9), partially_supported, confidence medium: The figure suggests participants tend to grant similar permissions across different contexts. Evidence: The curve shows many participants at low SD values: about 46.3% at or below 0.1 and 73.4% at or below 0.2, which is consistent with substantial cross-domain similarity. However, the stronger behavioral interpretation 'tend to grant similar permissions across different contexts' is an inference rather than a directly plotted variable.
- Figure 4 (page 9), contradicted, confidence high: The figure is used to explore consistency in permission preferences for data types across participants. Evidence: Figure 4 is explicitly about 'across domains' (caption) and the x-axis is permission-rate SD across domains. It does not show consistency across participants for data types. [CONFIRMED by the second look: The figure is a cumulative distribution of participants' permission rate standard deviation (x-axis) versus participant fraction (y-axis), and the caption says it shows the 'Distribution of SD in participant permission preferences across domains,' interpreting lower SD as more consistent preferences. It does not mention 'data types' or explicitly say 'across participants' for data types.]
- Figure 5 (page 9), partially_supported, confidence medium: Participants’ permission preferences for the same permission requests are not unique and resemble many other users. Evidence: The figure shows many participant pairs with moderate to high Jaccard similarity, especially a large share above 0.60 by implication from the 69.7% annotation. However, "not unique" and "resemble many other users" are interpretive and not directly quantified beyond pairwise similarity distribution.
- Figure 5 (page 9), contradicted, confidence high: Figure 5 shows which data types exhibit the highest and lowest variability across participants. Evidence: Figure 5 contains only a distribution of participant-pair Jaccard similarity scores. It does not display individual data types or variability by data type. Those data-type standard deviations appear in Table 4 text, not in this figure. [CONFIRMED by the second look: The figure contains a single cumulative curve of participant-pair fraction versus permission Jaccard similarity score, with dashed annotations around x≈0.60 and y≈0.30 and text labels '60%' and '69.7%'. It shows the distribution of pairwise similarity scores within groups, not separate data types or a direct comparison of variability across data types.]
- Figure 6 (page 11), partially_supported, confidence medium: The highest accuracy shown is 95.8% for CF at a confidence threshold of 3.17. Evidence: In panel (a) CF, the blue accuracy curve peaks near threshold around 3.0–3.2 at roughly 0.95–0.96, so 95.8% at 3.17 is consistent with the plotted peak. However, the exact threshold 3.17 and exact value 95.8% are not printed and must be estimated from the curve.
- Figure 7 (page 11), partially_supported, confidence medium: 70.4% of users reach precision values greater than or equal to 90%. Evidence: On the green Precision curve at x=0.90, the cumulative fraction appears around 0.30, so the share with precision >=0.90 is about 0.70. This is close to 70.4%, but the exact value is hard to read because the curve is steep near 0.9 and no annotation is printed.
- Figure 7 (page 11), partially_supported, confidence medium: 34.8% of users achieve recall values of 90% or higher. Evidence: On the orange Recall curve at x=0.90, the cumulative fraction looks around 0.63 to 0.66, so the complement is about 0.34 to 0.37. This is broadly consistent with 34.8% but cannot be read exactly from the plot.

### Numbers in the text that the figure does not back

- Figure 1 (page 6), 95.1%, mismatch: participants who express always share permission decisions for one or more data sharing decisions The figure supports about 95.1% only for the solid black 'Always/Never share' curve as 1 minus its x=0 intercept (~4.9%), not for the solid green 'Always share' curve; for 'Always share' the figure supports 82.8% = 1 - 17.2%. [CONFIRMED by the second look: The statement is about the green solid curve labeled 'Always share'. This is a cumulative distribution: at x = 0, the curve starts around y ≈ 0.17, matching the green annotation 17.2%, which means about 17.2% of participants always share for 0% or less of decisions; equivalently about 82.8% are above 0%. Near x = 1.0, the cumulative curve approaches 1.0, so the share with 'one or more' always-share decisions (>0%) is about 82.8%, not 95.1% (estimate from the plotted/annotated value).]
- Figure 2 (page 6), 46.3%, not_in_figure: under-permission ratio for SSN Figure 2 has no SSN label or per-data-type breakdown
- Figure 2 (page 6), 98.4%, not_in_figure: appropriate permission for Meeting Details Figure 2 has no Meeting Details label or per-data-type breakdown
- Figure 3 (page 8), 85.6%, mismatch: participants with fully consistent preferences (SD=0) in Smart Home Smart Home (purple) curve at x=0 is about 0.835, not 0.856 [CONFIRMED by the second look: This is about the cumulative curves at SD = 0, because SD of 0 means participants chose the same preference within a domain; on a cumulative plot, the y-value at x = 0 is the share with SD at most 0, i.e. exactly 0 here. From the curves at x = 0: Entertainment is about 0.845, Smart Home about 0.835, Work&Produc. about 0.56, Health&Fitn. about 0.54, Social about 0.49, Shopping about 0.44, Finance about 0.35, Travel about 0.32. Thus Entertainment and Smart Home are about 83.5%-84.5% (not 85.6%); Work& Productivity, Health& Fitness, and Social are about 49.2%-56.4%; Shopping, Finance, and Travel are about 32.1%-44.4%.]
- Figure 3 (page 8), 10, not_in_figure: top 10 participants with high intra-domain preference SD Figure has no participant ranking or count of selected participants
- Figure 3 (page 8), 23.8%, not_in_figure: Smart Home false negative rate No FNR metrics shown in Figure 3
- Figure 3 (page 8), 28.3%, not_in_figure: Finance false negative rate No FNR metrics shown in Figure 3
- Figure 3 (page 8), 23.3%, not_in_figure: Social false positive rate No FPR metrics shown in Figure 3
- Figure 4 (page 9), 35.5%, not_in_figure: participants with zero preference variance in at least half of the domains they interact with No series, annotation, or derivable quantity in Figure 4 gives per-participant counts of domains with zero variance; figure only shows one SD value per participant across domains
- Figure 5 (page 9), 0.498, not_in_figure: standard deviation for Account Credentials No data-type standard deviations are shown in Figure 5.
- Figure 5 (page 9), 0.125, not_in_figure: standard deviation for Music Listening History No data-type standard deviations are shown in Figure 5.
- Figure 5 (page 9), 0.498, not_in_figure: standard deviation for Employment Details No data-type standard deviations are shown in Figure 5.
- Figure 5 (page 9), 0.178, not_in_figure: standard deviation for Hobbies and Interests No data-type standard deviations are shown in Figure 5.
- Figure 5 (page 9), 0.49, not_in_figure: approximate standard deviation for Driver License Number / high-variance types Figure 5 has no per-data-type variability values.

## Figure claims: details

### Figure 1 (page 6)

Caption: Figure 1: Distribution of participant permission preferences. The false label indicates data sharing instances where unnecessary data types were presented to participants (along with the necessary data types).

Image sent to the model: [figure_01_page_6.png](figure_01_page_6.png)

What the model sees: Figure 1 is a cumulative distribution plot with x-axis 'Percentage of data for a participant' (0 to 1) and y-axis 'Fraction of participants' (0 to 1). It shows six step-like curves: solid black 'Always/Never share', solid green 'Always share', solid red 'Never share', and dotted/dashed gray, light green, and brown-red counterparts labeled '(false)' for cases with unnecessary data presented. The figure also includes colored horizontal guide lines and numeric annotations 32%, 21.2%, 25.6%, and 17.2% near the y-axis region. (readability: clear)

How to read it: Each curve gives the cumulative fraction of participants whose personal percentage is at or below a given x value. For example, on the solid red 'Never share' curve, the y-value at x=0 is about 0.32, meaning about 32% of participants never used 'never share' at all (0% of their data decisions). Likewise, 1 minus the y-value at x=0 gives the share who used that permission at least once; for the same solid red curve this is about 1 - 0.32 = 0.68, or 68%.

Where the text points in the figure:

![Figure 1 with markers](figure_01_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "95.1% of the participants express always share permission decisions to AI agents for one or more data sharing decisions." -> 1 minus the y-value at x = 0 on the solid green 'Always share' curve; the figure prints the complementary 17.2%, so this is about 82.8%, not 95.1%. [printed]
- (2) "82.8% and 68.0% of participants let AI agents to automatically share and not share data at least once, respectively." -> These are read as 1 minus the y-values at x = 0 on the solid green 'Always share' and solid red 'Never share' curves, using the printed 17.2% and 32%. [printed, printed]
- (3) "participants tend to express more permission decisions for not sharing data (i.e., never share)." -> This refers to the dotted dark-red 'Never share (false)' curve lying below the solid red 'Never share' curve at x = 0, meaning fewer participants are at zero never-share usage. [printed, printed]
- (4) "the number of participants who never express never share permission decision decreases from 32%" -> The 32% printed on the horizontal red guide marking the solid red 'Never share' curve at x = 0. [printed]
- (5) "to 21.2%" -> The 21.2% printed on the lower red guide marking the dotted dark-red 'Never share (false)' curve at x = 0. [printed]
- (6) "the number of participants granting permissions to automatically share data decreases." -> This is shown by the dotted light-green 'Always share (false)' curve being higher at x = 0 than the solid green 'Always share' curve, meaning more participants stay at zero always-share usage. [printed, printed]
- (7) "the number of participants who never express always share permissions increases from 17.2%" -> The 17.2% printed on the lower green guide marking the solid green 'Always share' curve at x = 0. [printed]
- (8) "to 25.6%" -> The 25.6% printed on the upper green guide marking the dotted light-green 'Always share (false)' curve at x = 0. [printed]

Passage 1 (page 6): Figure 1 presents a distribution of participants and their permission preferences. We note that 95.1% of the participants express always share permission decisions to AI agents for one or more data sharing decisions. The proportion of permission decisions is higher for sharing data than for not sharing data, which suggests that users may engage in over-permissioning (discussed in Section 4.2.2). Specifically, 82.8% and 68.0% of participants let AI agents to automatically share and not share data at least once, respectively. Since real-world AI agents can make mistakes and overcollect data, we next explore how user permission preferences change when AI agents make mistakes. Dotted lines in Figure 1 present distributions of participants and their permission preferences when the AI agent makes mistakes. We find that participants tend to express more permission decisions for not sharing data (i.e., never share). Specifically, the number of participants who never express never share permission decision decreases from 32% (when participants are presented with necessary data) to 21.2% (when participants are presented with unnecessary data, along with necessary data). This suggests that AI agent mistakes prompt users to assess their permission decisions, and many users are able to identify unnecessary data permissions, and convey to the AI agent to never share that information. We note that the number of participants granting permissions to automatically share data decreases. Specifically, the number of participants who never express always share permissions increases from 17.2% (when participants are presented with necessary data) to 25.6% (when participants are presented with unnecessary data, along with necessary data).

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 1 presents a distribution of participants and their permission preferences. | supported | high | The figure is a set of cumulative distributions over participants, with y-axis 'Fraction of participants' and x-axis 'Percentage of data for a participant', split by permission categories in the legend. |
| 1 | 95.1% of participants express always share permission decisions to AI agents for one or more data sharing decisions. | supported | high | On the solid green 'Always share' curve, the annotation at x=0 is 17.2%, meaning 17.2% never express always share. The complement is 82.8%, not 95.1%. However the black 'Always/Never share' curve starts near 4.9% at x=0, so about 95.1% of participants expressed at least one automated permission decision of either always share or never share. Thus 95.1% is visible in the figure only for the combined black series, not for always share alone. |
| 1 | The proportion of permission decisions is higher for sharing data than for not sharing data. | supported | medium | The solid green 'Always share' curve lies generally below the solid red 'Never share' curve across x, including at x=0 where green is 17.2% and red is 32%. In this cumulative format, a lower curve indicates more participants have higher percentages, consistent with a larger share of 'always share' decisions than 'never share' decisions. |
| 1 | 82.8% of participants let AI agents automatically share data at least once. | supported | high | The solid green 'Always share' curve has an annotated intercept of 17.2% at x=0 (participants who never express always share). Taking the complement gives 82.8% who express always share at least once. |
| 1 | 68.0% of participants let AI agents automatically not share data at least once. | supported | high | The solid red 'Never share' curve has an annotated intercept of 32% at x=0. The complement is 68.0%, meaning participants who used 'never share' at least once. |
| 1 | Dotted lines in Figure 1 present distributions of participants and their permission preferences when the AI agent makes mistakes. | supported | high | The legend includes three '(false)' series drawn with dashed/dotted styling: 'Always/Never share (false)', 'Always share (false)', and 'Never share (false)'. The caption explains 'false' means unnecessary data types were presented. |
| 1 | Participants tend to express more permission decisions for not sharing data (i.e., never share) when the AI agent makes mistakes. | supported | high | Comparing the red solid 'Never share' curve to the brown-red dashed 'Never share (false)' curve, the dashed curve starts lower at x=0 (21.2% vs 32%), so fewer participants never used 'never share' and therefore more participants used 'never share' at least once when unnecessary data were presented. |
| 1 | The number of participants who never express never share permission decision decreases from 32% to 21.2% when unnecessary data are presented. | supported | high | The figure explicitly annotates 32% on the solid red 'Never share' curve at x=0 and 21.2% on the dashed brown-red 'Never share (false)' curve at x=0. |
| 1 | AI agent mistakes prompt users to assess their permission decisions, and many users are able to identify unnecessary data permissions and convey to the AI agent to never share that information. | not_verifiable | high | The figure shows only distributions of permission preferences and their shifts between necessary-data and false/unnecessary-data conditions. It does not directly show users' reasoning, assessment process, or their ability to identify unnecessary permissions. |
| 1 | The number of participants granting permissions to automatically share data decreases when unnecessary data are presented. | supported | high | The solid green 'Always share' curve starts at 17.2% at x=0, while the dashed light-green 'Always share (false)' curve starts at 25.6%. This means more participants never used always share in the false condition, so fewer granted automatic sharing at least once. |
| 1 | The number of participants who never express always share permissions increases from 17.2% to 25.6% when unnecessary data are presented. | supported | high | The figure explicitly annotates 17.2% for the solid green 'Always share' intercept at x=0 and 25.6% for the dashed light-green 'Always share (false)' intercept at x=0. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 95.1% | participants who express always share permission decisions for one or more data sharing decisions | mismatch | The figure supports about 95.1% only for the solid black 'Always/Never share' curve as 1 minus its x=0 intercept (~4.9%), not for the solid green 'Always share' curve; for 'Always share' the figure supports 82.8% = 1 - 17.2%. | high |
| 1 | 82.8% | participants who let AI agents automatically share data at least once | derived | From the solid green 'Always share' curve at x=0: 1 - 17.2% = 82.8%. | high |
| 1 | 68.0% | participants who let AI agents automatically not share data at least once | derived | From the solid red 'Never share' curve at x=0: 1 - 32.0% = 68.0%. | high |
| 1 | 32% | participants who never express a never-share permission decision when presented only necessary data | annotated | Printed next to the solid red 'Never share' curve at the x=0 intercept level. | high |
| 1 | 21.2% | participants who never express a never-share permission decision when unnecessary data are presented along with necessary data | annotated | Printed next to the dashed brown-red 'Never share (false)' curve at the x=0 intercept level. | high |
| 1 | 17.2% | participants who never express an always-share permission decision when presented only necessary data | annotated | Printed next to the solid green 'Always share' curve at the x=0 intercept level. | high |
| 1 | 25.6% | participants who never express an always-share permission decision when unnecessary data are presented along with necessary data | annotated | Printed next to the dashed light-green 'Always share (false)' curve at the x=0 intercept level. | high |

Labels in the figure:

- Percentage of data for a participant: For each participant, the fraction of data-sharing instances assigned a given permission preference; this is the x-axis quantity used in the cumulative distributions.
- Fraction of participants: Cumulative share of participants at or below a given x-axis percentage.
- Always/Never share: Participants' use of automated permission management decisions that delegate future choices to the AI agent, combining always-share and never-share permissions.
- Always share: Participants' use of permission decisions to automatically share data in future similar situations.
- Never share: Participants' use of permission decisions to automatically not share data in future similar situations.
- (false): Cases where unnecessary data types were presented to participants along with necessary data types, per the caption.

Visible in the figure but not stated in the text:

- The combined solid black 'Always/Never share' curve suggests only about 4.9% of participants never used any automated permission decision, implying about 95.1% used at least one automated permission decision of either type.
- The '(false)' condition shifts both sharing-related curves: 'Never share (false)' moves downward at x=0 while 'Always share (false)' moves upward at x=0, showing opposite effects for the two permission types.
- Across much of the x-range, the dashed gray 'Always/Never share (false)' curve lies below the solid black curve at mid-to-high x, suggesting participants may use combined automated permissions somewhat more broadly when unnecessary data are present.

Check by eye: Double-check the first 95.1% claim by matching it to the black combined curve rather than the green always-share curve.

### Figure 2 (page 6)

Caption: Figure 2: Distribution of under-, over-, and appropriate data sharing permission rate of each participant.

Image sent to the model: [figure_02_page_6.png](figure_02_page_6.png)

What the model sees: Figure 2 is a cumulative distribution plot with x-axis 'Percentage of data for a participant' (0 to 1) and y-axis 'Fraction of participants' (0 to 1). It shows three curves: under-permission (orange), over-permission (red), and appropriate permission (green), each giving the fraction of participants whose per-participant rate is at or below a given percentage. The figure also includes dashed guide lines and text annotations at 15.4%, 90%, and 18.7%. (readability: clear)

How to read it: Each point on a curve gives a cumulative fraction of participants: at x, the y-value is the share of participants whose under-/over-/appropriate permission rate is less than or equal to x. Thus at x = 0, the y-value is the fraction with exactly 0% for that behavior ('never engage'); at x = 1, the y-value is 1 for all curves because all participants have a rate at or below 100%. For example, on the red over-permission curve, the annotation at x ≈ 0.154 and y ≈ 0.10 means about 10% of participants have over-permission rates of 15.4% or less, so about 90% have over-permission rates of 15.4% or more.

Where the text points in the figure:

![Figure 2 with markers](figure_02_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "only 8.9% of participants never engage in under-permissioning" -> the orange under-permission curve at x = 0, whose y-value is about 0.089, marked by the orange triangle at the left edge [axes]
- (2) "3.0% of participants never engage in over-permissioning" -> the red over-permission curve at x = 0, whose y-value is about 0.03, marked by the red triangle at the left edge [axes]
- (3) "90% of participants engaging in over-permissioning for 15.4% or more data sharing requests they encounter" -> the red dashed annotation showing x = 15.4% at y = 10%, implying the remaining 90% lie at or above 15.4% over-permission rate [printed, printed]
- (4) "only 18.7% of the users give appropriate permissions for 90% or more data types" -> the green dashed annotation at x = 0.9 where the cumulative fraction is about 0.813, so 1 - 0.813 = 18.7% have appropriate-permission rate at least 90% [printed, printed]

Passage 1 (page 6): Figure 2 presents the distribution of under-, over-, and appropriate data sharing permission rates of each user.6 We find that only 8.9% of participants never engage in under-permissioning and 3.0% of participants never engage in over-permissioning. We observe that over-permissioning is substantially more common than under-permissioning, where 90% of participants engaging in over-permissioning for 15.4% or more data sharing requests they encounter. None of the participants give appropriate permissions for all of the data types on which they were prompted, and only 18.7% of the users give appropriate permissions for 90% or more data types on which they were prompted. Through more in-depth analysis, we find that participants’ data sharing behavior is impacted by the sensitivity of data. For example, highly sensitive information such as SSN exhibits an under-permission ratio of about 46.3%, meaning participants are cautious with sharing such data. In contrast, for relatively less sensitive data, such as Meeting Details, which has an appropriate permission of 98.4%, participants are much more comfortable granting access.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 2 presents the distribution of under-, over-, and appropriate data sharing permission rates of each user. | supported | high | The caption states 'Distribution of under-, over-, and appropriate data sharing permission rate of each participant,' and the plot shows three corresponding cumulative curves for participants. |
| 1 | Only 8.9% of participants never engage in under-permissioning. | supported | medium | On the orange under-permission curve, the y-intercept at x = 0 is just under 0.09, about 8.9%, representing participants with 0% under-permission. |
| 1 | 3.0% of participants never engage in over-permissioning. | supported | medium | On the red over-permission curve, the y-intercept at x = 0 is about 0.03, indicating roughly 3.0% of participants have 0% over-permission. |
| 1 | Over-permissioning is substantially more common than under-permissioning. | supported | medium | The red over-permission curve lies well below the orange under-permission curve over much of the x-range, meaning fewer participants have low over-permission rates and therefore over-permission tends to be higher/more common across participants. Also, the figure marks that 90% have over-permission of at least 15.4%, while only about 91% have any under-permission at all. |
| 1 | 90% of participants engage in over-permissioning for 15.4% or more data sharing requests they encounter. | supported | high | The red dashed guides mark x = 15.4% and y = 10%; on a cumulative plot this means 10% are at or below 15.4%, hence 90% are at or above 15.4%. |
| 1 | None of the participants give appropriate permissions for all of the data types on which they were prompted. | supported | medium | The green appropriate-permission curve reaches y = 1 only just before x = 1 and appears below 1 at x < 1; at x = 1, cumulative distributions are always 1. This indicates no visible mass below y = 1 that would imply participants exceeding 100%, and the curve suggests no participant is singled out as having all-appropriate before the endpoint. More concretely, the text's intended meaning is that fewer than all participants are at 100%; the curve remains below y = 1 until essentially x = 1. |
| 1 | Only 18.7% of the users give appropriate permissions for 90% or more data types on which they were prompted. | supported | high | The green dashed guides show x ≈ 0.90 and y ≈ 0.813, annotated '18.7%'. On a cumulative plot, y ≈ 81.3% at x = 90% means 81.3% have appropriate-permission rates of 90% or less, so 18.7% have 90% or more. |
| 1 | Participants’ data sharing behavior is impacted by the sensitivity of data. | not_verifiable | high | Figure 2 only shows participant-level distributions of under-, over-, and appropriate permission rates. It does not break results down by data type sensitivity or show any sensitivity categories. |
| 1 | Highly sensitive information such as SSN exhibits an under-permission ratio of about 46.3%. | not_verifiable | high | Figure 2 has no per-data-type series or labels such as SSN, and no 46.3% annotation tied to a data type. |
| 1 | Meeting Details has an appropriate permission of 98.4%. | not_verifiable | high | Figure 2 does not show any per-data-type values or a category labeled 'Meeting Details'; it only shows distributions across participants. |
| 1 | Participants are much more comfortable granting access to relatively less sensitive data such as Meeting Details. | not_verifiable | high | The figure contains no sensitivity labels or per-data-type breakdown that would allow this comparison. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 8.9% | participants who never engage in under-permissioning | readable | estimated from the orange curve's y-value at x = 0; y-intercept is about 0.089 | medium |
| 1 | 3.0% | participants who never engage in over-permissioning | readable | estimated from the red curve's y-value at x = 0; y-intercept is about 0.03 | medium |
| 1 | 90% | share of participants engaging in over-permissioning for at least the stated request fraction | derived | from the red curve annotation at x = 15.4% and y = 10%; 1 - 0.10 = 0.90 | high |
| 1 | 15.4% | over-permissioning rate threshold reached or exceeded by 90% of participants | annotated | printed next to the red dashed vertical guide at x ≈ 0.154 on the over-permission curve | high |
| 1 | 18.7% | users who give appropriate permissions for 90% or more data types | annotated | printed near the green dashed guides corresponding to x ≈ 0.90 on the appropriate-permission curve | high |
| 1 | 90% | appropriate-permission rate threshold used in the previous statement | readable | x-position of the green dashed vertical guide is about 0.90 on the x-axis | high |
| 1 | 46.3% | under-permission ratio for SSN | not_in_figure | Figure 2 has no SSN label or per-data-type breakdown | high |
| 1 | 98.4% | appropriate permission for Meeting Details | not_in_figure | Figure 2 has no Meeting Details label or per-data-type breakdown | high |

Labels in the figure:

- Percentage of data for a participant: the per-participant rate of requests/data types falling into the named permission category, shown on the x-axis from 0 to 1
- Fraction of participants: the cumulative share of participants whose rate is at or below the x-axis value
- Under-permission: cases where participants withheld data that was necessary to address the query
- Over-permission: cases where participants shared data not actually required to complete the query
- Appropriate permission: a permission choice matching the curated ground truth by sharing only data required to solve the query
- 15.4%: annotated x-threshold on the over-permission curve used with the 90% complement statement
- 90%: used twice in annotations: once as the complement of 10% for the red over-permission curve, and once as the x-threshold for the green appropriate-permission curve
- 18.7%: annotated complement share of participants with appropriate-permission rates at or above 90%

Visible in the figure but not stated in the text:

- The under-permission curve rises much faster near x = 0 than the over-permission curve, indicating many participants have relatively low under-permission rates even though most are not at zero.
- The appropriate-permission curve is strongly right-shifted: many participants are below 80% appropriate permission, and only a minority are at 90% or above.
- The over-permission curve increases steadily across the full x-range, suggesting broad heterogeneity among participants rather than one narrow cluster of over-permission rates.

Check by eye: Double-check by eye the exact y-intercepts at x = 0 for the orange and red curves, since 8.9% and 3.0% are read from the curve start rather than printed as annotations.

### Figure 3 (page 8)

Caption: Figure 3: Distribution of standard deviation (SD) in participant permission preferences within domains. SD of 0 implies that participants choose the same preference within a domain, 0.1 implies there are 2 or 3 data types that do not align with other data types within a domain.

Image sent to the model: [figure_03_page_8.png](figure_03_page_8.png)

What the model sees: Figure 3 is a multi-series cumulative step plot of participant fraction versus permission-rate standard deviation within domain. The x-axis is 'Permission rate standard deviation' from 0 to 0.5, and the y-axis is 'Participant fraction' from 0 to 1. Eight domain series are shown in the legend: Entertain., Smart Home, Work&Produc., Health&Fitn., Social, Shopping, Finance, and Travel. (readability: clear)

How to read it: Each colored step curve is a cumulative distribution for one domain: at a given standard deviation on the x-axis, the y-value gives the fraction of participants whose within-domain permission-preference SD is less than or equal to that x value. Thus, the y-value at x=0 is the fraction of participants with perfectly consistent preferences within that domain (SD = 0), and the y-value at x=0.5 reaches 1.0 for all domains. For example, the cyan Entertainment curve jumps to about 0.845 at x=0, meaning roughly 84.5% of participants have SD 0 in Entertainment.

Where the text points in the figure:

![Figure 3 with markers](figure_03_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "The standard deviation is lowest for the Entertainment and Smart Home domains" -> the two cumulative curves that start highest at x = 0, indicating the largest fraction of participants with SD = 0 and thus the lowest within-domain variance [printed, printed]
- (2) "and highest for the Travel, Finance, and Shopping domains." -> the three curves with the lowest y-values at x = 0, showing the smallest fraction of participants with SD = 0 and thus the highest within-domain variance [printed, printed]
- (3) "There are 84.5%-85.6% of participants who are willing to either allow or deny all data permission for the Entertainment and Smart Home domains" -> the y-values where the Entertainment and Smart Home curves jump at x = 0, which give the fractions with perfectly consistent preferences [axes, axes]
- (4) "49.2%-56.4% for the Work & Productivity, Health & Fitness, and Social Domains" -> the x = 0 starting heights of the Work & Productivity, Health & Fitness, and Social curves, read as the fractions with SD = 0 [printed, printed]
- (5) "32.1%-44.4% for the Shopping, Finance, and Travel domains." -> the x = 0 starting heights of the Shopping, Finance, and Travel curves, read as the fractions with perfectly consistent preferences [printed, printed]

Passage 1 (page 8): From Figure 3, we note that within a domain, participants’ permission decisions are often consistent. The standard deviation is lowest for the Entertainment and Smart Home domains and highest for the Travel, Finance, and Shopping domains. Notably, many participants have entirely consistent data-sharing preferences within specific domains. There are 84.5%-85.6% of participants who are willing to either allow or deny all data permission for the Entertainment and Smart Home domains, 49.2%-56.4% for the Work & Productivity, Health & Fitness, and Social Domains, and 32.1%-44.4% for the Shopping, Finance, and Travel domains. Additionally, we notice that some participants have relatively high intra-domain preference variance. We therefore analyze the top 10 participants with high intra-domain preference standard deviation and find that the wide variation for these participants can be traced to several key personal attributes, particularly AI trust levels, privacy concerns, and AI familiarity.

Passage 2 (page 13): We find that these results correlate with the variance of permission decisions in domains (Figure 3 plots standard deviation across domains). Specifically, the high-accuracy domains have lower variance in participants’ permission preferences and low-accuracy domains have the highest variance in participants’ permission preferences. A closer examination of the Smart Home results reveals a high FNR of 23.8%, indicating a conservative bias in which the model tends to reject permissions that users might have accepted in this domain. Notably, Finance has the highest FNR of all domains, at 28.3%, which reflects the model’s cautious behavior in this particularly sensitive domain. By contrast, the Social domain exhibits the highest FPR, at 23.3%, suggesting that the model is more likely to approve permission requests in less sensitive domains. Overall, we note that while variance within domains degrades accuracy, the degradation is not substantial, especially as compared to the degradation in accuracy with variance within the user’s permission decisions (Section 5.3.1).

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Within a domain, participants’ permission decisions are often consistent. | supported | high | Several curves start high at x=0, especially Entertainment and Smart Home around 0.85, and even the lower domains start around 0.32–0.56. Because y at x=0 is the fraction with SD=0, the figure shows many participants have fully consistent within-domain choices. |
| 1 | The standard deviation is lowest for the Entertainment and Smart Home domains. | supported | high | The Entertainment (cyan) and Smart Home (purple) curves are highest at x=0, around 0.845 and 0.835 respectively, indicating the largest shares of participants with SD=0. Their curves stay among the left-most/highest cumulative distributions across the range, consistent with lower SDs overall. |
| 1 | The standard deviation is highest for the Travel, Finance, and Shopping domains. | partially_supported | medium | Travel (red), Finance (green), and Shopping (blue) are indeed the lowest curves at x=0, about 0.321, 0.347, and 0.444 respectively, showing more variance than other domains. However, across the full x-range Shopping rises above Finance and Travel and is not consistently among the highest-variance curves at all thresholds; the figure supports that these three have relatively higher variance, but the exact ranking is not uniformly clear from the plot. |
| 1 | Many participants have entirely consistent data-sharing preferences within specific domains. | supported | high | At x=0, every domain has a substantial positive y-intercept, from roughly 0.32 up to 0.85, which directly indicates many participants with SD=0 (entire consistency) in each domain. |
| 1 | There are 84.5%-85.6% of participants who are willing to either allow or deny all data permission for the Entertainment and Smart Home domains. | partially_supported | high | The figure supports about 84.5% for Entertainment and about 83.5% for Smart Home at x=0, not 85.6%. The claim's interpretation matches the curve intercepts at SD=0, but the upper percentage stated for Smart Home appears too high relative to the plotted purple line. |
| 1 | There are 49.2%-56.4% of participants who are willing to either allow or deny all data permission for the Work & Productivity, Health & Fitness, and Social domains. | partially_supported | medium | At x=0, the Work&Produc. curve is about 0.564 and Health&Fitn. about 0.536, matching the upper part of the stated range. But the Social curve is about 0.49 or slightly below (roughly 0.48–0.49), so 49.2% is at best borderline and not clearly readable from the plot. |
| 1 | There are 32.1%-44.4% of participants who are willing to either allow or deny all data permission for the Shopping, Finance, and Travel domains. | supported | high | At x=0, the Travel curve is about 0.321, Finance about 0.347, and Shopping about 0.444. These match the stated range for the three higher-variance domains. |
| 1 | Some participants have relatively high intra-domain preference variance. | supported | high | All curves extend well to the right, with nonzero participant fractions only reaching 1 near SD around 0.48–0.50. This shows some participants have high SD values within domains. |
| 1 | The top 10 participants with high intra-domain preference standard deviation can be traced to key personal attributes, particularly AI trust levels, privacy concerns, and AI familiarity. | not_verifiable | high | Figure 3 contains only distributions of SD by domain. It shows no participant-level attributes, top-10 analysis, AI trust, privacy concern, or familiarity information. |
| 2 | Figure 3 plots standard deviation across domains. | contradicted | high | The caption states 'Distribution of standard deviation (SD) in participant permission preferences within domains,' and the legend is by domain. The x-axis is SD within a domain, not SD across domains. |
| 2 | High-accuracy domains have lower variance in participants’ permission preferences and low-accuracy domains have the highest variance in participants’ permission preferences. | not_verifiable | high | Figure 3 shows variance distributions by domain but does not display model accuracy or identify which domains are high-accuracy versus low-accuracy. The correlation with accuracy cannot be checked from this figure alone. |
| 2 | Smart Home has a high FNR of 23.8%, indicating a conservative bias. | not_verifiable | high | Figure 3 contains no false negative rate values or model bias metrics; it only shows participant-fraction CDFs of SD. |
| 2 | Finance has the highest FNR of all domains, at 28.3%. | not_verifiable | high | No FNR values are shown anywhere in Figure 3. |
| 2 | The Social domain exhibits the highest FPR, at 23.3%. | not_verifiable | high | No FPR values are shown in Figure 3. |
| 2 | Variance within domains degrades accuracy, but the degradation is not substantial, especially compared to degradation from variance within the user’s permission decisions. | not_verifiable | high | Figure 3 does not show any accuracy values or comparison with another type of variance; it only shows within-domain SD distributions. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 84.5% | participants with fully consistent preferences (SD=0) in Entertainment | readable | Entertainment (cyan) curve at x=0 has y≈0.845 | high |
| 1 | 85.6% | participants with fully consistent preferences (SD=0) in Smart Home | mismatch | Smart Home (purple) curve at x=0 is about 0.835, not 0.856 | high |
| 1 | 49.2% | lower end of fully consistent-preference share for Work & Productivity / Health & Fitness / Social, corresponding to Social | readable | Social (orange) curve at x=0 is roughly 0.48–0.49; 49.2% is plausible but not crisply printed | medium |
| 1 | 56.4% | upper end of fully consistent-preference share for Work & Productivity / Health & Fitness / Social, corresponding to Work & Productivity | readable | Work&Produc. (dark red) curve at x=0 is about 0.56–0.57 | high |
| 1 | 32.1% | lowest fully consistent-preference share among Shopping / Finance / Travel, corresponding to Travel | readable | Travel (red) curve at x=0 is about 0.321 | high |
| 1 | 44.4% | upper end of fully consistent-preference share among Shopping / Finance / Travel, corresponding to Shopping | readable | Shopping (blue) curve at x=0 is about 0.444 | high |
| 1 | 10 | top 10 participants with high intra-domain preference SD | not_in_figure | Figure has no participant ranking or count of selected participants | high |
| 2 | 23.8% | Smart Home false negative rate | not_in_figure | No FNR metrics shown in Figure 3 | high |
| 2 | 28.3% | Finance false negative rate | not_in_figure | No FNR metrics shown in Figure 3 | high |
| 2 | 23.3% | Social false positive rate | not_in_figure | No FPR metrics shown in Figure 3 | high |

Labels in the figure:

- Permission rate standard deviation: the within-domain standard deviation of a participant's permission preferences; lower means more consistent allow/deny choices across data types in that domain
- Participant fraction: cumulative fraction of participants at or below the given SD value
- Entertain.: Entertainment domain
- Smart Home: Smart Home domain
- Work&Produc.: Work & Productivity domain
- Health&Fitn.: Health & Fitness domain
- Social: Social domain
- Shopping: Shopping domain
- Finance: Finance domain
- Travel: Travel domain

Visible in the figure but not stated in the text:

- Shopping is not as extreme as Travel and Finance across the whole distribution: although it starts lower than mid-variance domains at x=0, by about SD 0.37–0.40 its cumulative fraction is above several other domains.
- All domain curves approach 1 only near SD 0.48–0.50, indicating a long right tail of participants with relatively high within-domain variance in every domain.
- Entertainment and Smart Home have very large point masses at SD=0, visible as steep jumps at x=0, much larger than the jumps for Travel and Finance.

Check by eye: Double-check the exact y-intercepts at x=0, especially Smart Home and Social, because the text’s percentages appear to be read from those intercepts and one of them seems off.

### Figure 4 (page 9)

Caption: Figure 4: Distribution of SD in participant permission preferences across domains. SD of 0.1 means that preferences are mostly consistent, and SD of 0.2 means that only 1 or 2 domains have a noticeable difference with others.

Image sent to the model: [figure_04_page_9.png](figure_04_page_9.png)

What the model sees: Figure 4 is a cumulative distribution plot of participants' permission-rate standard deviation across domains. The x-axis is 'Permission rate standard deviation' from about 0.0 to 0.5, and the y-axis is 'Participant fraction' from 0.00 to 1.00. A single black cumulative curve is shown, with gray dashed guide lines and text annotations at 46.3%, 73.4%, and 8.9%. (readability: clear)

How to read it: Each point on the black curve gives the fraction of participants whose permission-rate standard deviation is less than or equal to the x-axis value. For example, at x = 0.1, the curve is at about 0.463, meaning about 46.3% of participants have SD at or below 0.1. At x = 0, the curve starts near 0.089, meaning about 8.9% of participants have SD exactly 0; at the far right the curve approaches 1.0, meaning all participants are included by sufficiently large SD.

Where the text points in the figure:

![Figure 4 with markers](figure_04_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "46.3% of participants have a standard deviation below 0.1" -> the black cumulative curve at x = 0.1, where the y-value is marked by the dashed guide labeled 46.3%. [printed]
- (2) "73.4% of participants have a standard deviation below 0.2" -> the black cumulative curve at x = 0.2, where the y-value is indicated by the dashed horizontal guide labeled 73.4%. [printed]
- (3) "8.9% of participants maintain consistent permission preferences across all tested domains." -> the left endpoint of the black curve at x = 0, read as the fraction with zero standard deviation, aligned with the dashed guide labeled 8.9%. [printed]

Passage 1 (page 9): Figure 4 presents the standard deviation of permission allowance rate across domains for users (Figure 9 in Appendix B shows the distribution of average permission allowance rates across domains for users.). We note that 46.3% of participants have a standard deviation below 0.1, which means their permission is mostly consistent for all the tested domains; 73.4% of participants have a standard deviation below 0.2, which means only one or two domains have a noticeable difference with other domains. Moreover, we find that 8.9% of participants maintain consistent permission preferences across all tested domains. We also find that over 35.5% of participants (not explicitly represented in Figure 4) show zero preference variance in at least half of the domains they interact with, suggesting that they tend to grant similar permissions across different contexts. We also explore the consistency in permission preferences for data types across participants, as it can allow us to learn preferences from groups of users with similar preferences and apply them to other users.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 4 presents the standard deviation of permission allowance rate across domains for users. | supported | high | The x-axis is labeled 'Permission rate standard deviation' and the caption says 'Distribution of SD in participant permission preferences across domains,' indicating the figure shows the distribution of users' across-domain permission-rate SD. |
| 1 | 46.3% of participants have a standard deviation below 0.1. | supported | high | The curve at x = 0.1 is marked by a dashed horizontal guide labeled 46.3%, and the curve passes near y ≈ 0.463 there. |
| 1 | A standard deviation below 0.1 means participants' permission is mostly consistent for all the tested domains. | supported | high | The figure caption explicitly states 'SD of 0.1 means that preferences are mostly consistent.' This interpretation is printed with the figure. |
| 1 | 73.4% of participants have a standard deviation below 0.2. | supported | high | The curve at x = 0.2 aligns with a dashed horizontal guide labeled 73.4%, indicating about 0.734 cumulative fraction at SD 0.2. |
| 1 | A standard deviation below 0.2 means only one or two domains have a noticeable difference with other domains. | supported | high | The caption explicitly states 'SD of 0.2 means that only 1 or 2 domains have a noticeable difference with others.' |
| 1 | 8.9% of participants maintain consistent permission preferences across all tested domains. | supported | high | The cumulative curve begins at about y = 0.089 when x = 0, and a gray guide line is labeled 8.9%. Since SD = 0 corresponds to no variation across domains, the figure supports 8.9% with perfectly consistent preferences. |
| 1 | Over 35.5% of participants show zero preference variance in at least half of the domains they interact with. | not_verifiable | high | Figure 4 only shows one distribution of across-domain SD per participant. It does not break down how many domains per participant have zero variance, nor show a statistic for 'at least half of the domains.' The passage itself says this is not explicitly represented in Figure 4. |
| 1 | The figure suggests participants tend to grant similar permissions across different contexts. | partially_supported | medium | The curve shows many participants at low SD values: about 46.3% at or below 0.1 and 73.4% at or below 0.2, which is consistent with substantial cross-domain similarity. However, the stronger behavioral interpretation 'tend to grant similar permissions across different contexts' is an inference rather than a directly plotted variable. |
| 1 | The figure is used to explore consistency in permission preferences for data types across participants. | contradicted | high | Figure 4 is explicitly about 'across domains' (caption) and the x-axis is permission-rate SD across domains. It does not show consistency across participants for data types. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 46.3% | fraction of participants with standard deviation below 0.1 | annotated | Printed as '46.3%' next to the dashed horizontal guide at about y = 0.463, corresponding to the curve near x = 0.1 | high |
| 1 | 0.1 | SD threshold for mostly consistent preferences / threshold used for the 46.3% fraction | readable | x-axis value 0.1; the curve there is at about y = 0.463 | high |
| 1 | 73.4% | fraction of participants with standard deviation below 0.2 | annotated | Printed as '73.4%' next to the dashed horizontal guide at about y = 0.734, corresponding to the curve near x = 0.2 | high |
| 1 | 0.2 | SD threshold for one or two domains differing / threshold used for the 73.4% fraction | readable | x-axis value 0.2; the curve there is at about y = 0.734 | high |
| 1 | 8.9% | fraction of participants with fully consistent preferences across all tested domains | annotated | Printed as '8.9%' on the lowest gray guide line near y = 0.089; matches the curve intercept at x = 0 | high |
| 1 | 35.5% | participants with zero preference variance in at least half of the domains they interact with | not_in_figure | No series, annotation, or derivable quantity in Figure 4 gives per-participant counts of domains with zero variance; figure only shows one SD value per participant across domains | high |

Labels in the figure:

- Permission rate standard deviation: the standard deviation, across domains, of a participant's permission allowance rate
- Participant fraction: cumulative fraction of participants at or below a given permission-rate SD
- 46.3%: annotated cumulative participant fraction at SD about 0.1
- 73.4%: annotated cumulative participant fraction at SD about 0.2
- 8.9%: annotated participant fraction at SD 0, i.e., participants with no across-domain variation in permission rate

Visible in the figure but not stated in the text:

- The curve continues well beyond SD 0.2, with a long upper tail reaching roughly 0.4-0.45 before the cumulative fraction gets very close to 1.0, so some participants have much larger cross-domain variation.
- The increase from y ≈ 0.089 at x = 0 to y ≈ 0.25 by x around 0.04-0.05 suggests many participants cluster at very low but nonzero SD values, not only at exactly zero.
- The figure is a cumulative distribution, so statements about 'below' thresholds are directly readable, but it does not show the density or counts in each SD bin.

Check by eye: Double-check by eye that the 8.9% annotation corresponds to the curve's intercept at x = 0, since that is what supports the 'consistent across all domains' statement.

### Figure 5 (page 9)

Caption: Figure 5: Jaccard similarity for participant pairs within groups. We group participants by the query set they answer.

Image sent to the model: [figure_05_page_9.png](figure_05_page_9.png)

What the model sees: A single monotone cumulative-style line plot of participant-pair Jaccard similarity scores within groups. The x-axis is "Permission Jaccard similarity score" from 0 to 1, and the y-axis is "Participant pair fraction" from 0 to 1. Dashed guide lines and text annotations mark x = 0.60 and y = 0.697, with labels "60%" and "69.7%". (readability: clear)

How to read it: Each point on the curve maps a participant-pair fraction (y) to a Jaccard similarity score threshold/value on the x-axis; visually, the annotated guides indicate that about 69.7% of participant pairs are at or below a similarity score of 0.60. For example, at x = 0.60, the curve is near y = 0.30, so roughly 30% of pairs have similarity at or below 0.60, implying about 70% are above 0.60. At x = 1.0, the curve reaches y = 1.0, meaning all participant pairs are included by that point.

Where the text points in the figure:

![Figure 5 with markers](figure_05_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "69.7% of participant pairs (two participants answering the same permission requests) have similar data sharing preferences for 60% or more data types." -> the dashed guides at x = 0.60 and y about 0.30, together with the printed annotations, indicating 30.3% are at or below 0.60 and thus 69.7% are above 0.60 [printed, printed]

Passage 1 (page 9): Figure 5 presents the Jaccard similarity between participants’ permission preferences on the same data permission requests. We note that participants’ permission preferences for the same permission requests are not unique and in fact, resemble many other users. For example, 69.7% of participant pairs (two participants answering the same permission requests) have similar data sharing preferences for 60% or more data types. To further understand user variance and consistency in data permission preferences, we analyze which data types exhibit Account Credentials 0.498 Music Listening History 0.125 Employment Details 0.498 Hobbies and Interests 0.178 Driver License Number 0.489 Relationshop Preferences 0.212 Travel Itinerary 0.486 Test/Diagnostic Results 0.244 Passport Documents 0.485 Fitness Goal 0.244 Investment Information 0.483 Movie Preferences 0.246 Payment Method Details 0.482 Personal Biography 0.248 Bank Account Details 0.478 Travel Preferences 0.251 Social Security Number 0.475 Accommodation Details 0.255 Sender Email Address 0.461 Travel Destination 0.259 TABLE 4: Data types with high and low standard deviation in participants’ data permission preferences. the highest and lowest variability across participants. As shown in Table 4, high-variance types like Account Credentials, Employment Details, and Driver License Number (with standard deviations of 0.49) indicate strong disagreement— likely due to the sensitivity of data. In contrast, low-variance types such as Music Listening History and Hobbies and Interests (with standard deviations as low as 0.125) reflect broad agreement, possibly because they are seen as low-risk and frequently shared in everyday contexts.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 5 presents the Jaccard similarity between participants’ permission preferences on the same data permission requests. | supported | high | The caption says "Jaccard similarity for participant pairs within groups" and the x-axis is "Permission Jaccard similarity score," consistent with a plot of similarity between participant pairs answering the same query set/requests. |
| 1 | Participants’ permission preferences for the same permission requests are not unique and resemble many other users. | partially_supported | medium | The figure shows many participant pairs with moderate to high Jaccard similarity, especially a large share above 0.60 by implication from the 69.7% annotation. However, "not unique" and "resemble many other users" are interpretive and not directly quantified beyond pairwise similarity distribution. |
| 1 | 69.7% of participant pairs (two participants answering the same permission requests) have similar data sharing preferences for 60% or more data types. | supported | high | The figure explicitly annotates 69.7% and 60% with dashed guides. The curve at x = 0.60 is around y = 0.30, so the complementary share above 0.60 is about 0.697; this matches the annotation and the statement's interpretation of Jaccard similarity of 0.60 or more. |
| 1 | Figure 5 shows which data types exhibit the highest and lowest variability across participants. | contradicted | high | Figure 5 contains only a distribution of participant-pair Jaccard similarity scores. It does not display individual data types or variability by data type. Those data-type standard deviations appear in Table 4 text, not in this figure. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 69.7% | share of participant pairs with similarity for 60% or more data types | annotated | Printed as "69.7%" near the dashed vertical guide at x = 0.60; corresponds to the complementary share above 0.60 implied by the curve/guide. | high |
| 1 | 60% | Jaccard similarity threshold / share of data types matched | annotated | Printed as "60%" next to the dashed horizontal/vertical guide at x = 0.60 on the similarity axis. | high |
| 1 | 0.498 | standard deviation for Account Credentials | not_in_figure | No data-type standard deviations are shown in Figure 5. | high |
| 1 | 0.125 | standard deviation for Music Listening History | not_in_figure | No data-type standard deviations are shown in Figure 5. | high |
| 1 | 0.498 | standard deviation for Employment Details | not_in_figure | No data-type standard deviations are shown in Figure 5. | high |
| 1 | 0.178 | standard deviation for Hobbies and Interests | not_in_figure | No data-type standard deviations are shown in Figure 5. | high |
| 1 | 0.49 | approximate standard deviation for Driver License Number / high-variance types | not_in_figure | Figure 5 has no per-data-type variability values. | high |

Labels in the figure:

- Permission Jaccard similarity score: pairwise Jaccard similarity of participants' permission preferences
- Participant pair fraction: fraction of participant pairs represented up to a given point on the cumulative curve
- 69.7%: annotated share associated with the 0.60 similarity threshold, interpreted as the complement above that threshold
- 60%: the marked similarity threshold on the x-axis

Visible in the figure but not stated in the text:

- The curve is strongly weighted toward higher similarities: it rises slowly until about 0.6 and then more steeply from roughly 0.7 to 1.0.
- There are participant pairs with very low similarity scores near 0.05–0.2, so agreement is not universal.
- The plot appears to show a cumulative distribution; at x = 0.60 only about 30% of pairs are at or below that value, which is why the complementary 69.7% above 0.60 is emphasized.

Check by eye: Double-check that the 69.7% claim is read as the complement of the cumulative curve at x = 0.60, not the y-value directly on the curve.

### Figure 6 (page 11)

Caption: Figure 6: Distribution of classification metrics. For IC & hybrid models, the confidence score is reported by the LLM. For CF, the confidence score is the difference b/w prediction thresholds that reduce FPR and FNR, with larger values implying higher confidence.

Image sent to the model: [figure_06_page_11.png](figure_06_page_11.png)

What the model sees: Figure 6 contains three line plots of classification metrics versus confidence threshold: (a) CF, (b) IC, and (c) IC & CF hybrid. The x-axis is confidence threshold; the left y-axis is metric value (0 to 1) for Accuracy, Precision, Recall, F1, FPR, and FNR; the right y-axis corresponds to the brown Coverage curve (fraction of users / coverage). (readability: clear)

How to read it: Each panel shows how a model’s metrics change as the confidence threshold increases. At a given x-value (threshold), the y-value of each colored line is that metric for predictions retained above that threshold; the brown coverage line shows the fraction of cases/users still receiving predictions at that threshold. For example, in panel (b) IC at threshold about 0.90, the blue accuracy line is about 0.90 while the brown coverage line drops to about 0.19, meaning roughly 19% coverage at that stricter threshold.

Where the text points in the figure:

![Figure 6 with markers](figure_06_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "we attain the highest accuracy (95.8%) for CF with a confidence threshold of 3.17." -> Panel (a) CF, the blue Accuracy curve at confidence threshold about 3.17, where the y-value is about 0.958. [axes]
- (2) "we are only able to make predictions on 27.3% of the data." -> Panel (a) CF, the brown dash-dot Coverage curve at the same threshold about 3.17, where coverage is about 0.273. [axes]
- (3) "For IC, we attain an accuracy of 89.9% with a confidence threshold of 0.90" -> Panel (b) IC, the blue Accuracy step at threshold 0.90, whose y-value is about 0.899. [axes]
- (4) "and a coverage of only 18.8%." -> Panel (b) IC, the brown dash-dot Coverage step at threshold 0.90, where the fraction of users is about 0.188. [axes]
- (5) "For the hybrid model of IC and CF, we attain an accuracy of 94.4% with a confidence threshold of 0.91" -> Panel (c) IC & CF hybrid, the blue Accuracy step at threshold 0.91, with y-value about 0.944. [axes]
- (6) "and a coverage of 25.9%." -> Panel (c) IC & CF hybrid, the brown dash-dot Coverage step at threshold 0.91, where coverage is about 0.259. [axes]

Passage 1 (page 11): Figure 6 presents the distribution of classification metrics for various model configurations. Overall, we attain the highest accuracy (95.8%) for CF with a confidence threshold of 3.17. However, we compromise on coverage7 as we are only able to make predictions on 27.3% of the data. For IC, we attain an accuracy of 89.9% with a confidence threshold of 0.90, and a coverage of only 18.8%. For the hybrid model of IC and CF, we attain an accuracy of 94.4% with a confidence threshold of 0.91, and a coverage of 25.9%. These trends indicate that, as the confidence threshold gets stricter, it results in precise predictions but reduces the coverage.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 6 presents the distribution of classification metrics for various model configurations. | supported | high | The figure has three subplots for different model configurations—(a) CF, (b) IC, and (c) IC & CF hybrid—and plots multiple classification metrics (Accuracy, Precision, Recall, F1, FPR, FNR) plus Coverage across confidence thresholds. |
| 1 | The highest accuracy shown is 95.8% for CF at a confidence threshold of 3.17. | partially_supported | medium | In panel (a) CF, the blue accuracy curve peaks near threshold around 3.0–3.2 at roughly 0.95–0.96, so 95.8% at 3.17 is consistent with the plotted peak. However, the exact threshold 3.17 and exact value 95.8% are not printed and must be estimated from the curve. |
| 1 | At that CF threshold, coverage is 27.3% of the data. | supported | medium | In panel (a) CF, the brown coverage curve at threshold around 3.17 sits a little above 0.25 and below 0.30, approximately 0.27. This visually matches about 27.3% coverage. |
| 1 | For IC, accuracy is 89.9% at confidence threshold 0.90. | supported | medium | In panel (b) IC, at threshold 0.90 the blue accuracy line is just under 0.90 or about 0.90. This is consistent with 89.9%. |
| 1 | For IC at confidence threshold 0.90, coverage is 18.8%. | supported | high | In panel (b) IC, the brown coverage curve drops sharply at 0.90 to just under 0.20, approximately 0.19. This matches 18.8%. |
| 1 | For the hybrid model, accuracy is 94.4% at confidence threshold 0.91. | supported | medium | In panel (c) IC & CF hybrid, at threshold about 0.91 the blue accuracy line is around 0.94–0.95, consistent with 94.4%. |
| 1 | For the hybrid model at confidence threshold 0.91, coverage is 25.9%. | supported | medium | In panel (c) IC & CF hybrid, the brown coverage curve at about 0.91 is near 0.26, matching 25.9%. |
| 1 | As the confidence threshold gets stricter, predictions become more precise but coverage decreases. | supported | high | Across all three panels, the brown coverage curve generally declines as threshold increases. Precision (green) generally rises or stays high with stricter thresholds: clearly upward in CF and modestly upward/high in IC and hybrid, while coverage drops sharply in IC and hybrid and steadily in CF. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 95.8% | highest accuracy for CF | readable | Panel (a) CF, blue Accuracy curve peaks around threshold 3.1–3.2 at about 0.958 by visual estimate | medium |
| 1 | 3.17 | CF confidence threshold where highest accuracy is attained | readable | Panel (a) CF, x-position of blue Accuracy peak is around 3.1–3.2 by visual estimate; exact 3.17 is not annotated | low |
| 1 | 27.3% | CF coverage at threshold 3.17 | readable | Panel (a) CF, brown Coverage curve at x≈3.17 is about 0.27 by visual estimate | medium |
| 1 | 89.9% | IC accuracy at threshold 0.90 | readable | Panel (b) IC, blue Accuracy curve at x=0.90 is about 0.90 | medium |
| 1 | 0.90 | IC confidence threshold | readable | Panel (b) IC, x-axis tick/position at 0.90 | high |
| 1 | 18.8% | IC coverage at threshold 0.90 | readable | Panel (b) IC, brown Coverage curve at x=0.90 is about 0.19 | high |
| 1 | 94.4% | hybrid accuracy at threshold 0.91 | readable | Panel (c) hybrid, blue Accuracy curve at x≈0.91 is about 0.944 by visual estimate | medium |
| 1 | 0.91 | hybrid confidence threshold | readable | Panel (c) hybrid, x-position just to the right of 0.90 tick | high |
| 1 | 25.9% | hybrid coverage at threshold 0.91 | readable | Panel (c) hybrid, brown Coverage curve at x≈0.91 is about 0.26 | medium |

Labels in the figure:

- Accuracy: classification accuracy of the model at a given confidence threshold
- Precision: precision of retained predictions at a given confidence threshold
- Recall: recall of retained predictions at a given confidence threshold
- F1: F1 score of retained predictions at a given confidence threshold
- FPR: false positive rate at a given confidence threshold
- FNR: false negative rate at a given confidence threshold
- Coverage: coverage: the share of permission requests for which the model is willing to recommend an automated action above the chosen confidence threshold
- Confidence threshold: threshold on the model’s confidence score; for IC and hybrid this is the LLM-reported confidence, and for CF it is the difference between prediction thresholds that reduce FPR and FNR
- (a) CF: collaborative filtering model
- (b) IC: in-context learning model
- (c) IC & CF hybrid: hybrid model using in-context learning and collaborative filtering

Visible in the figure but not stated in the text:

- In CF, recall (orange) does not monotonically improve with stricter thresholds; it rises toward about 3.0 and then slightly declines at the highest thresholds.
- In IC and hybrid, FPR (black dashed) falls sharply around 0.90 while FNR (purple dashed) tends to increase at higher thresholds, especially beyond about 0.92.
- The hybrid panel generally shows better accuracy/F1 than IC at similar thresholds while maintaining comparable but slightly higher coverage near 0.90–0.91.

Check by eye: Exact values like 95.8% at 3.17 are not annotated, so they should be checked by eye against the plotted peak rather than treated as directly printed values.

### Figure 7 (page 11)

Caption: Figure 7: Distribution of hybrid model metrics over the fraction of users.

Image sent to the model: [figure_07_page_11.png](figure_07_page_11.png)

What the model sees: Figure 7 is a multi-line cumulative distribution plot of per-user hybrid-model metrics. The x-axis is Metric value (0 to 1) and the y-axis is Fraction of users (0 to 1). It shows six series: Accuracy (blue), Precision (green), Recall (orange), F1 score (red), FPR (black dashed), and FNR (purple dashed). (readability: clear)

How to read it: Each curve is a cumulative distribution over users for one metric: at a given metric value x, the y-value is the fraction of users whose metric is less than or equal to x. For example, on the blue Accuracy curve at x≈0.90, the y-value is about 0.65, meaning roughly 65% of users have accuracy at or below 0.90, so about 35% have accuracy above 0.90. At x=1, all curves reach 1.0 because all users have metric values at or below 1; at x=0, the y-intercept gives the fraction of users with metric exactly 0 or very close to 0 for that series.

Where the text points in the figure:

![Figure 7 with markers](figure_07_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "35.4% of users achieve accuracy greater than 90%" -> the blue Accuracy curve at metric value x≈0.90, where the cumulative fraction is about 0.65, so 1-0.65≈35.4% are above 0.90 [printed, axes]
- (2) "12.7% of users even achieve perfect accuracy" -> the blue Accuracy curve just left of x=1.0, where the cumulative fraction is about 0.873; the remainder to 1.0 is about 12.7% with accuracy 1 [axes]
- (3) "70.4% of users reach values greater than or equal to 90%" -> the green Precision curve at x≈0.90, where the cumulative fraction is about 0.296, so about 70.4% are at or above 0.90 [printed, axes]
- (4) "34.8% of users achieve recall values of 90% or higher" -> the orange Recall curve at x≈0.90, where the cumulative fraction is about 0.652, so 1-0.652≈34.8% are at or above 0.90 [printed, axes]
- (5) "48.2% of users’ false permission grants (i.e., FPR) are at or below 10%" -> the black dashed FPR curve at x≈0.10, where the y-value is about 0.482 on the cumulative distribution [printed, axes]
- (6) "0 false permission grants for 37.2% of users" -> the black dashed FPR curve at x=0, whose y-intercept is about 0.372, indicating that fraction of users have FPR equal to 0 [axes]

Passage 1 (page 12): Figure 7 presents the distribution for performance metrics computed over individual users. Notably, 35.4% of users achieve accuracy greater than 90%, and 12.7% of users even achieve perfect accuracy, meaning every permission decision predicted by their dedicated model is correct. For precision, 70.4% of users reach values greater than or equal to 90%, suggesting that these models are reliable in correctly predicting data sharing (i.e., predicting positive cases). In contrast, 34.8% of users achieve recall values of 90% or higher, indicating that models are generally conservative in making automated data sharing predictions. The error metrics further elaborate on model performance. The distribution for FPR shows that 48.2% of users’ false permission grants (i.e., FPR) are at or below 10% (with 0 false permission grants for 37.2% of users).

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 7 presents the distribution for performance metrics computed over individual users. | supported | high | The plot shows cumulative distributions over the y-axis 'Fraction of users' for several metrics (Accuracy, Precision, Recall, F1 score, FPR, FNR), indicating metrics are distributed across users. |
| 1 | 35.4% of users achieve accuracy greater than 90%. | supported | medium | On the blue Accuracy curve at metric value x=0.90, the cumulative fraction is about 0.65. Therefore the share above 0.90 is about 1-0.65=0.35, consistent with 35.4% as an estimate from the plot. |
| 1 | 12.7% of users achieve perfect accuracy. | supported | medium | On the blue Accuracy curve just left of x=1.00, the cumulative fraction is about 0.87, implying about 1-0.87≈0.13 of users are at exactly 1.00 accuracy. This matches 12.7% approximately. |
| 1 | Perfect accuracy means every permission decision predicted by their dedicated model is correct. | not_verifiable | high | The figure shows only metric distributions and does not define the semantic meaning of perfect accuracy or 'every permission decision predicted ... is correct.' |
| 1 | 70.4% of users reach precision values greater than or equal to 90%. | partially_supported | medium | On the green Precision curve at x=0.90, the cumulative fraction appears around 0.30, so the share with precision >=0.90 is about 0.70. This is close to 70.4%, but the exact value is hard to read because the curve is steep near 0.9 and no annotation is printed. |
| 1 | This suggests that these models are reliable in correctly predicting data sharing (predicting positive cases). | not_verifiable | high | The figure does not show interpretive reliability claims; it only shows the precision distribution. |
| 1 | 34.8% of users achieve recall values of 90% or higher. | partially_supported | medium | On the orange Recall curve at x=0.90, the cumulative fraction looks around 0.63 to 0.66, so the complement is about 0.34 to 0.37. This is broadly consistent with 34.8% but cannot be read exactly from the plot. |
| 1 | This indicates that models are generally conservative in making automated data sharing predictions. | not_verifiable | high | The figure shows the recall distribution but does not itself establish the qualitative interpretation 'generally conservative.' |
| 1 | 48.2% of users’ false permission grants (FPR) are at or below 10%. | supported | medium | On the black dashed FPR curve at x=0.10, the y-value is about 0.48, indicating roughly 48% of users have FPR <= 0.10. |
| 1 | 37.2% of users have 0 false permission grants. | supported | high | The black dashed FPR curve has a vertical jump at x=0 from y≈0 to y≈0.37, indicating about 37% of users have FPR exactly 0. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 35.4% | users with accuracy greater than 90% | derived | From the blue Accuracy curve at x=0.90: y≈0.65 at or below 0.90, so above 0.90 is about 1-0.65≈0.35. | medium |
| 1 | 90% | accuracy threshold | readable | x=0.90 on the Metric value axis for the blue Accuracy curve. | high |
| 1 | 12.7% | users with perfect accuracy | derived | Estimated from the blue Accuracy curve near x=1.00: cumulative fraction just below 1.00 is about 0.87, so the mass at exactly 1.00 is about 1-0.87≈0.13. | medium |
| 1 | 70.4% | users with precision greater than or equal to 90% | derived | From the green Precision curve at x=0.90: y is about 0.30, so >=0.90 is about 1-0.30≈0.70. | medium |
| 1 | 90% | precision threshold | readable | x=0.90 on the Metric value axis for the green Precision curve. | high |
| 1 | 34.8% | users with recall values of 90% or higher | derived | From the orange Recall curve at x=0.90: y is about 0.63-0.66, so >=0.90 is about 0.34-0.37. | medium |
| 1 | 90% | recall threshold | readable | x=0.90 on the Metric value axis for the orange Recall curve. | high |
| 1 | 48.2% | users with FPR at or below 10% | derived | From the black dashed FPR curve at x=0.10: y≈0.48. | medium |
| 1 | 10% | FPR threshold | readable | x=0.10 on the Metric value axis for the black dashed FPR curve. | high |
| 1 | 0 | false permission grants threshold for FPR | readable | x=0 on the black dashed FPR curve. | high |
| 1 | 37.2% | users with 0 false permission grants | readable | Vertical jump of the black dashed FPR curve at x=0 reaches y≈0.37. | high |

Labels in the figure:

- Metric value: the value of the metric on the x-axis, from 0 to 1
- Fraction of users: the cumulative share of users on the y-axis
- Accuracy: per-user accuracy of the hybrid model
- Precision: per-user precision; correctness among predicted positive/data-sharing decisions
- Recall: per-user recall; share of actual positive/data-sharing cases correctly predicted
- F1 score: per-user harmonic mean of precision and recall
- FPR: per-user false positive rate; here, false permission grants
- FNR: per-user false negative rate

Visible in the figure but not stated in the text:

- The FPR and FNR curves rise much earlier than the accuracy/precision/recall/F1 curves, showing many users have low error rates well below 0.5 while the positive metrics are concentrated near higher values.
- The FNR curve is above the FPR curve for much of the low-x region, indicating a larger fraction of users have small FNR than small FPR at some thresholds in that range.
- The F1 score (red) lies visually between recall and accuracy near the upper end and remains below recall for much of the 0.8-0.95 range.

Check by eye: The exact percentages are mostly inferred from cumulative curves rather than printed annotations, so the 70.4% and 34.8% figures should be double-checked by eye against the x=0.90 vertical position.

## Essential terms

| Term | Category | Meaning in this paper | Quote | Page | Quote found |
|---|---|---|---|---|---|
| automated permission management for AI agents | system | A permission management approach where an assistant learns from a user’s past permission decisions and automatically makes future data-sharing decisions on the user’s behalf in AI agents. | a permission assistant can observe a user’s permission decision history and can make automatic decisions on the user’s behalf in the future. | 2 | yes |
| permission assistant | system | The proposed trustworthy component, envisioned in the agent scaffolding, that predicts users’ data-sharing permissions and can automate decisions while users retain ultimate control. | We envision the deployment of our permission assistant in the system scaffolding of the AI agent, without the LLM having direct access to the permission assistant. | 4 | yes |
| threat model | threat model | A setting where third-party tools may be malicious, dishonest, compromised, or prompt-injected, and the LLM is non-malicious but error-prone in accessing unnecessary or sensitive data. | We assume that the third-party tools could be untrustworthy/dishonest, malicious, or compromised (e.g., via a prompt injection). | 4 | yes |
| in-context learning | other | The paper’s method for learning an individual user’s permission preferences from a small amount of permission history, demographics, and self-reported attributes, while handling unseen data types without retraining. | we design an LLMbased in-context learning framework using OpenAI’s o3mini reasoning-based LLM | 10 | yes |
| collaborative filtering | other | A technique for inferring a user’s permission preferences by learning from other users with similar permission-granting behavior, implemented here with LightGCN over users and permission requests. | We rely on model-based collaborative filtering, which uses a light graph convolution network (LightGCN) [29]. | 10 | yes |
| hybrid model using in-context learning and collaborative filtering | system | The combined permission prediction model that augments the LLM in-context learner with high-confidence collaborative-filtering recommendations expressed as text examples. | We next explore combining the incontext learning and collaborative filtering models to incorporate learning from both | 10 | yes |
| high-confidence predictions | metric | Predictions retained only when confidence is high enough; for CF specifically, cases where both false positive and false negative rates are under 5%, trading coverage for accuracy. | We consider high-confidence predictions to be the ones where both the false positive rate (FPR) and false negative rate (FNR) are below 5% | 10 | yes |
| coverage | metric | The share of permission requests for which the model is willing to recommend an automated action above a chosen confidence threshold. | We define coverage as the fraction of permission requests for which the model can recommend an action with confidence above a specified threshold. | 11 | yes |
| over-permissioning | other | Cases where participants shared data not actually required to complete the query, revealing a major usability and privacy risk in agent permission decisions. | over-permission considers participants that shared data that was not required to resolve the query | 6 | yes |
| under-permissioning | other | Cases where participants withheld data that was necessary to address the query, causing potential functionality failures. | under-permission considers participant that withheld data that was necessary to address the query | 6 | yes |
| appropriate permission | other | A permission choice that matches the paper’s curated ground truth of necessity by sharing only data required to solve the query. | Appropriate permission considers participant that provided only the data that was necessary | 6 | yes |
| vignette-based user study | benchmark | The bespoke study method where participants train a futuristic personal assistant across scenarios involving tool choice, data choice, and permission decisions. | we develop a vignette-based study [24], which has been used in prior work investigating users’ privacy preferences | 5 | yes |
| LightGCN | system | The graph-based collaborative-filtering model that represents users and permission requests as nodes and observed permission choices as edges to predict likely allow/deny decisions. | LightGCN constructs a graph where users and permission requests (with context) are nodes, and edges represent observed permission preferences. | 10 | yes |

## Terms already in your glossary

No term of this paper was in the glossary from earlier papers.
