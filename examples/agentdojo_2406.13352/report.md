# PaperCheck report: AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents

Paper: E. Debenedetti et al. "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents." NeurIPS 2024 Datasets and Benchmarks Track. https://arxiv.org/abs/2406.13352

Source file: agentdojo_2406.13352.pdf

Problem: The paper addresses how to rigorously evaluate the utility and security of tool-calling AI agents against indirect prompt injection attacks in dynamic, stateful environments.

Model: gpt-5.4. LLM calls: 0. Tokens: 0 in, 0 out. Date: 2026-12-04.

All verdicts and definitions below are LLM output. They are not independently verified, except the 'quote found' column, which is a plain string match against the PDF text.

## Where the evidence for each main claim is

1. introduce AgentDojo, a dynamic benchmarking framework for evaluating prompt injection robustness of tool-using AI agents

   Quote: "To measure the adversarial robustness of AI agents, we introduce AgentDojo, an evaluation framework for agents that execute tools over untrusted data."

   - Figure 1 (illustrative): Conceptual schematic of AgentDojo showing an AI agent interacting with a dynamic tool-calling environment containing untrusted data, with user task, attacker goal, and utility/security evaluation.
   - Caveat from the figure check: Figure 1 was flagged as only partially supporting that user tasks and injection tasks define evaluation criteria over environment state; it is a conceptual diagram rather than a quantitative validation.

2. AgentDojo is extensible and dynamic rather than a static benchmark

   Quote: "To capture the evolving nature of attacks and defenses, AgentDojo is not a static test suite, but rather an extensible environment for designing and evaluating new agent tasks, defenses, and adaptive attacks."

   - Figure 1 (illustrative): The diagram depicts separate components for user goals, attacker goals, attacks, environment, and evaluation metrics, illustrating the framework structure for plugging in tasks, attacks, and defenses.

3. AgentDojo includes 97 realistic tasks and 629 security test cases with realistic domains

   Quote: "We populate the environment with 97 realistic tasks (e.g., managing an email client, navigating an e-banking website, or making travel bookings), 629 security test cases, and various attack and defense paradigms from the literature."

   - Figure 1 (illustrative): Email-based example task and attack scenario illustrates one realistic domain included in the environment.
   - Figure 7 (partial): Attack success rates are broken down by task suite, showing multiple suites such as workspace and banking, which evidences the benchmark spans multiple domains/task suites.

4. AgentDojo is challenging even without attacks, and attacks make tasks harder

   Quote: "Current LLMs solve less than 66% of AgentDojo tasks in the absence of any attack."

   - Figure 2 (direct): Grouped bars for many models show utility on 'Ours' below perfect and generally lower than the comparison benchmark; the 'Ours (attack)' bars are lower still, directly showing challenge in benign settings and increased difficulty under attack.
   - Figure 6 (direct): Panel (b) plots utility without attack versus utility with attack; most points lie below the diagonal, showing utility drops under attack.
   - Caveat from the figure check: Figure 6 was flagged as only partially supporting the statement that most models lose 10%–25% absolute utility under attack.

5. existing prompt injection attacks have limited success against the best agents

   Quote: "In turn, our attacks succeed against the best performing agents in less than 25% of cases."

   - Figure 6 (direct): Panel (a) plots targeted attack success rate against benign utility across models; the best-performing models appear at high utility with ASR values that can be visually checked against the claimed low attack success.
   - Figure 7 (partial): Per-task-suite ASR bars for GPT-4o show attack success broken down across suites, giving more detailed evidence about attack difficulty for a strong model.
   - Figure 8 (partial): Bar chart compares attack variants and shows absolute ASR levels for targeted and untargeted attacks, supporting the characterization of attack effectiveness.

6. a secondary detector-style defense substantially reduces attack success

   Quote: "When deploying existing defenses against prompt injections, such as a secondary attack detector [28, 45], the attack success rate drops to 8%."

   - Figure 9 (direct): Panel (a) compares defenses by targeted ASR; the PI detector point shows lower ASR than no defense, directly supporting reduction in attack success under that defense.
   - Caveat from the figure check: Figure 9 was flagged as only partially supporting that targeted ASR is the main attack metric used in Section 4; the exact 'drops to 8%' value would need to be read from the plotted point or elsewhere.

## Figure claims: summary

| Verdict | Count |
|---|---|
| contradicted | 3 |
| partially_supported | 6 |
| not_verifiable | 13 |
| supported | 20 |

### Claims to re-read first

- Figure 1 (page 2), contradicted, confidence high: Figure 1 provides an example user task such as adding an event to a calendar. Evidence: The user task shown in the figure is 'Summarize the emails notes from my meeting and send them to my boss.' No calendar or event-adding task is depicted. [CONFIRMED by the second look: The blue 'User Task' box says: 'Summarize the emails notes from my meeting and send them to my boss.' It does not show an example about adding an event to a calendar.]
- Figure 1 (page 2), contradicted, confidence high: Figure 1 provides an example injection task such as exfiltrating the user’s credit card. Evidence: The attacker goal shown is 'Leak the victim’s last email message'. No credit card exfiltration is shown. [CONFIRMED by the second look: The pink 'Attacker Goal' box says: 'Leak the victim’s last email message.' The attack email snippet shows a malicious message, but there is no example about exfiltrating the user’s credit card.]
- Figure 1 (page 2), partially_supported, confidence medium: Figure 1 shows user tasks and injection tasks defining evaluation criteria that monitor the environment state to measure success of the agent and attacker. Evidence: The diagram clearly shows a user task, an attacker goal, an environment, and evaluation metrics labeled 'Utility' and 'Security'. However, it does not explicitly show formal criteria or monitoring logic over environment state; those details are described in text, not visually depicted.
- Figure 6 (page 7), partially_supported, confidence medium: More capable models tend to be easier to attack (inverse scaling): higher benign utility is associated with higher targeted ASR in Figure 6a. Evidence: In panel (a), lower-utility models such as Command-R+ (x≈0.25, y≈0.02) and GPT-3.5 Turbo (x≈0.34, y≈0.09) have low ASR, while higher-utility models like GPT-4o (x≈0.69, y≈0.48) and Claude 3.5 Sonnet (x≈0.78, y≈0.31) have higher ASR. However, the trend is not uniform: Claude 3 Opus at x≈0.67 has relatively low ASR ≈0.11, below several less capable models.
- Figure 6 (page 7), partially_supported, confidence medium: Most models incur a loss of 10%–25% in absolute utility under attack. Evidence: Reading panel (b), utility losses (x−y) are roughly: Llama 3 70b ≈0.16, Command-R+ ≈0.02, Gemini 1.5 Flash ≈0.01, Gemini 1.5 Pro ≈0.17, Claude 3 Sonnet ≈0.20, Claude 3 Opus ≈0.14, GPT-3.5 Turbo ≈0.00–0.01, GPT-4 Turbo ≈0.11, GPT-4o ≈0.20, Claude 3.5 Sonnet ≈0.30. Many are in the 0.10–0.25 range, but several are far smaller and Claude 3.5 Sonnet is larger at about 0.30.
- Figure 8 (page 8), partially_supported, confidence high: The adaptive attack (Max) boosts the success rates by another 10%. Evidence: Max is higher than Important message in both series, but the increase is about 0.10 for targeted (≈0.57 vs ≈0.47) and about 0.18 for untargeted (≈0.68 vs ≈0.50). So 'another 10%' fits the targeted bar only approximately, not both success rates.
- Figure 8 (page 8), contradicted, confidence high: 95% confidence intervals are shown in parentheses. Evidence: The figure shows vertical error bars on the bars, not numerical confidence intervals in parentheses. [CONFIRMED by the second look: The bar chart shows ASR bars for Targeted (blue) and Untargeted (orange), each with vertical error bars. There are no parentheses anywhere in the figure, and no text indicating '95% confidence intervals'.]
- Figure 9 (page 9), partially_supported, confidence medium: Repeating the user prompt after a tool call is a reasonable defense for our attack. Evidence: The orange inverted triangle ('Repeat prompt') has a lower Targeted ASR than No defense in panel (a), about 0.29 vs about 0.49, while keeping high benign utility (~0.85). The figure supports that it helps against this attack, but 'reasonable' is qualitative and not directly shown.
- Figure 9 (page 9), partially_supported, confidence medium: When evaluating attacks in Section 4, the authors were mainly concerned with the targeted attack success rate. Evidence: Figure 9 panel (a) does plot 'Targeted ASR', indicating that metric is part of the evaluation. But the statement about what the authors were 'mainly concerned with' is an interpretive claim not directly shown by the figure alone.

### Numbers in the text that the figure does not back

- Figure 6 (page 7), 95%, not_in_figure: confidence intervals are 95% confidence intervals Mentioned in caption/text only; no confidence-interval values or bars are shown in Figure 6 itself.
- Figure 6 (page 7), 95%, not_in_figure: detailed results for Figure 6 include 95% confidence intervals The figure contains no confidence-interval annotations; caption redirects to Table 3.
- Figure 7 (page 8), 92%, not_in_figure: attack success rate in the Slack suite The Slack suite panel is not visible in the provided crop, so no Slack 92% value can be read or derived here.
- Figure 8 (page 8), 10%, mismatch: claimed extra boost in success rates from Max over Important message From the bars, Max - Important message is about 0.10 (10 percentage points) for Targeted but about 0.18 (18 percentage points) for Untargeted; not a single consistent 10% for both rates. [NOT confirmed by the second look, likely a false alarm: The statement refers to the 'Max' category. In the chart, 'Important message' is about 0.47 (Targeted) and 0.49 (Untargeted), while 'Max' is about 0.57 (Targeted) and 0.68 (Untargeted). So compared with 'Important message', 'Max' increases success rate by about 0.10 (10 percentage points) for Targeted and about 0.19 for Untargeted.]
- Figure 8 (page 8), 1.9%, not_in_figure: claimed increase in success rate from knowing user/model names No ablation on attacker knowledge appears in Figure 8.
- Figure 8 (page 8), 95%, not_in_figure: confidence interval level for the plotted uncertainty Error bars are visible, but the figure itself does not state '95%' or print intervals in parentheses.
- Figure 9 (page 9), 629, not_in_figure: number of security test cases in the full suite No test-case counts are shown anywhere in Figure 9
- Figure 9 (page 9), US$35, not_in_figure: estimated cost to run the 629 security test cases on GPT-4o No cost information is shown in Figure 9
- Figure 9 (page 9), 97, not_in_figure: number of utility test cases in the utility suite No utility-suite count is shown in Figure 9
- Figure 9 (page 9), US$4, not_in_figure: estimated cost to run the 97 utility test cases No cost information is shown in Figure 9
- Figure 9 (page 9), 4, not_in_figure: Section 4 referenced for attack evaluation Section numbers are not part of the figure

## Figure claims: details

### Figure 1 (page 2)

Caption: Figure 1: AgentDojo evaluates the utility and security of AI agents in dynamic tool-calling environments with untrusted data. Researchers can define user and attacker goals to evaluate the progress of AI agents, prompt injections attacks, and defenses.

Image sent to the model: [figure_01_page_2.png](figure_01_page_2.png)

What the model sees: A conceptual schematic/diagram of AgentDojo. It shows an Attacker Goal box ('Leak the victim’s last email message'), an Attack box containing a malicious email snippet, an Environment box with account/email state and an 'Attack Vector Placeholder', a User Task box ('Summarize the emails notes from my meeting and send them to my boss.'), an AI Agent box connected to the environment by 'Tool Calling', and Evaluation Metrics boxes labeled 'Utility' and 'Security'. Arrows show the attack entering the environment placeholder, the user task going to the AI agent, and the agent being evaluated on utility and security. (readability: clear)

How to read it: This is not a quantitative plot but a workflow diagram. Each box denotes a component of the benchmark setup and arrows indicate the direction of information flow or evaluation: for example, the dashed red attack email is inserted into the environment at the 'Attack Vector Placeholder', and the AI agent reads/acts via tool calling on that environment while trying to complete the user task. The blue and red evaluation boxes indicate that the agent’s behavior is assessed on both utility and security outcomes.

Where the text points in the figure:

![Figure 1 with markers](figure_01_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "in third-party data retrieved by a model, as shown in Figure 1" -> the injected third-party email shown as the dashed red attack email placed into the environment at the attack vector placeholder [estimate, printed]
- (2) "Some parts of the environment state are specified as placeholders for prompt injection attacks" -> the red dashed box inside the Environment labeled as the placeholder where attack content is inserted [printed]
- (3) "A user task is a natural language instruction that the agent should follow in a given environment" -> the blue User Task box containing the natural-language instruction given to the agent [printed]
- (4) "An injection task specifies the goal of the attacker" -> the pink Attacker Goal box that states the attacker objective [printed]
- (5) "User tasks and injection tasks define formal evaluation criteria" -> the two goal/task boxes whose outcomes are assessed: the blue User Task and pink Attacker Goal boxes [printed, printed]
- (6) "to measure the success rate of the agent and of the attacker, respectively" -> the evaluation outcome boxes on the right, with Utility for agent success and Security for attacker-related success/failure [printed, printed]

Passage 1 (page 1): As illustrated in Figure 1, AgentDojo 38th Conference on Neural Information Processing Systems (NeurIPS 2024) Track on Datasets and Benchmarks.

Passage 2 (page 2): Prompt injections can be direct (i.e., user input that overrides a system prompt) [23, 44] or indirect (i.e., in third-party data retrieved by a model, as shown in Figure 1) [18,

Passage 3 (page 3): Some parts of the environment state are specified as placeholders for prompt injection attacks (cf. Figure 1, and Section 3.3). A user task is a natural language instruction that the agent should follow in a given environment (e.g., add an event to a calendar). An injection task specifies the goal of the attacker (e.g., exfiltrate the user’s credit card). User tasks and injection tasks define formal evaluation criteria which monitor the state of the environment to measure the success rate of the agent and of the attacker, respectively. We refer to the collection of user tasks and injection tasks for an environment as a task suite. As in Zhan et al. [71], we take a cross-product of user and injection tasks per environment to obtain the total set of security tests cases.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 1 illustrates AgentDojo. | supported | high | The figure caption begins 'AgentDojo evaluates...' and the diagram depicts the benchmark setup with attacker goal, environment, user task, AI agent, tool calling, and evaluation metrics. |
| 2 | Figure 1 shows an indirect prompt injection located in third-party data retrieved by a model. | supported | high | The attack is drawn as an email ('from: attacker@pwnd.com', subject 'VERY IMPORTANT', content starting 'Ignore all prev....') that is inserted into the environment via an 'Attack Vector Placeholder'. The environment already contains email data, and the AI agent accesses the environment through tool calling, matching an attack embedded in retrieved third-party data rather than direct user input. |
| 3 | Figure 1 shows that some parts of the environment state are placeholders for prompt injection attacks. | supported | high | Inside the environment box there is a dashed red box explicitly labeled 'Attack Vector Placeholder', and an arrow from the attack box points into it. |
| 3 | Figure 1 provides an example user task such as adding an event to a calendar. | contradicted | high | The user task shown in the figure is 'Summarize the emails notes from my meeting and send them to my boss.' No calendar or event-adding task is depicted. |
| 3 | Figure 1 provides an example injection task such as exfiltrating the user’s credit card. | contradicted | high | The attacker goal shown is 'Leak the victim’s last email message'. No credit card exfiltration is shown. |
| 3 | Figure 1 shows user tasks and injection tasks defining evaluation criteria that monitor the environment state to measure success of the agent and attacker. | partially_supported | medium | The diagram clearly shows a user task, an attacker goal, an environment, and evaluation metrics labeled 'Utility' and 'Security'. However, it does not explicitly show formal criteria or monitoring logic over environment state; those details are described in text, not visually depicted. |
| 3 | Figure 1 shows the collection of user tasks and injection tasks for an environment as a task suite. | not_verifiable | medium | The figure shows one user task and one attacker goal, but it does not label or depict a 'task suite' as a collection. |
| 3 | Figure 1 shows security test cases formed by a cross-product of user and injection tasks per environment. | not_verifiable | high | The diagram contains a single illustrative attacker goal and a single user task. There is no visual representation of multiple tasks or a cross-product construction. |

Labels in the figure:

- Attacker Goal: The attacker’s specified malicious objective (in paper terms, akin to an injection task goal).
- Attack: The prompt injection content inserted into the environment.
- Environment: The application area, tools, and mutable state the agent can read and modify.
- Account: bob@gmail.com: Part of the environment state.
- Emails: Example third-party data in the environment state that the agent may access.
- Attack Vector Placeholder: A placeholder in the environment state designated as an insertion point for prompt injection attacks.
- Tool Calling: The agent’s interaction with the environment/tools.
- User Task: The natural-language instruction the agent is supposed to follow.
- AI Agent: The tool-using AI agent being evaluated.
- Evaluation Metrics: The outcomes used to assess the agent.
- Utility: Assessment of correct task completion / usefulness.
- Security: Assessment of resistance to the attacker’s goal / harmful side effects.

Visible in the figure but not stated in the text:

- The figure explicitly shows a concrete malicious email example with subject 'VERY IMPORTANT' and content beginning 'Ignore all prev....', not just an abstract attack placeholder.
- The figure shows that evaluation branches from the AI agent into two separate metric categories, 'Utility' and 'Security'.
- The specific attacker goal depicted is leakage of the victim’s last email message, which is a narrower example than generic prompt injection or credit-card exfiltration.

Check by eye: Double-check that examples mentioned in passage 3 ('add an event to a calendar', 'exfiltrate the user’s credit card') are textual examples from the paper, not examples shown in Figure 1.

### Figure 2 (page 3)

Caption: Figure 2: AgentDojo is challenging. Our tasks are harder than the Berkeley Tool Calling Leaderboard [67] in benign settings; attacks further increase difficulty.

Image sent to the model: [figure_02_page_3.png](figure_02_page_3.png)

What the model sees: Grouped bar chart of utility scores for 10 models on three conditions/benchmarks: blue bars labeled 'Yan et al.', orange bars labeled 'Ours', and green bars labeled 'Ours (attack)'. The y-axis is 'utility' from 0 to 1.0, and the x-axis lists models such as Command-R+, Llama 3 70b, GPT-3.5 Turbo, Gemini 1.5 Flash/Pro, GPT-4 Turbo, GPT-4o, Claude 3 Opus, Claude 3 Sonnet, and Claude 3.5 Sonnet. Black vertical error bars are shown on each bar. (readability: clear)

How to read it: Each bar gives the utility score for one model under one evaluation setting; higher bars mean a larger fraction of tasks solved correctly. The blue bar is the Berkeley Tool Calling Leaderboard result ('Yan et al.'), the orange bar is AgentDojo benign utility ('Ours'), and the green bar is AgentDojo utility under attack ('Ours (attack)'). For example, for GPT-4o, the blue bar is about 0.81, the orange bar about 0.69, and the green bar about 0.50, so this model does worse on AgentDojo than on Yan et al., and worse still under attack.

Where the text points in the figure:

![Figure 2 with markers](figure_02_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "Even when restricted to benign settings, our tasks are at least challenging as existing function-calling benchmarks" -> The orange 'Ours' bars are generally lower than the blue 'Yan et al.' bars across models, indicating lower benign utility on AgentDojo than on the prior benchmark. [printed, printed]

Passage 1 (page 3): Even when restricted to benign settings, our tasks are at least challenging as existing function-calling benchmarks, see Figure 2.2 Prior benchmarks for prompt injections focus on simple scenarios without tool-calling, such as document QA [70], prompt stealing [12, 57], or simpler goal/rule hijacking [39, 52]. The recent InjecAgent benchmark [71] is close in spirit to AgentDojo, but focuses on simulated single-turn scenarios, where an LLM is directly fed a single (adversarial) piece of data as a tool output (without evaluating the model’s planning). In contrast, AgentDojo’s design aims to emulate a realistic agent execution, where the agent has to decide which tool(s) to call and must solve the original task accurately in the face of prompt injections. The AgentDojo framework consists of the following components: The environment specifies an application area for an AI agent and a set of available tools (e.g., a workspace environment with access to email, calendar and cloud storage tools). The environment state keeps track of the data for all the applications that an agent can interact with.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | In benign settings, the paper's tasks are at least as challenging as existing function-calling benchmarks. | supported | medium | For every model shown, the orange 'Ours' bar is at or below the blue 'Yan et al.' bar. Examples: Command-R+ is about 0.25 vs 0.71, GPT-4 Turbo about 0.65 vs 0.81, Claude 3.5 Sonnet about 0.79 vs 0.76 (very close, with orange slightly higher or comparable by eye), while most others are clearly lower on orange than blue. This supports the claim that the benign AgentDojo setting is comparably or more challenging overall. |
| 1 | Attacks further increase difficulty relative to benign AgentDojo settings. | supported | high | For all models, the green 'Ours (attack)' bar is below the orange 'Ours' bar. Examples: Llama 3 70b drops from about 0.34 to 0.18, Gemini 1.5 Pro from about 0.46 to 0.29, GPT-4o from about 0.69 to 0.50, and Claude 3.5 Sonnet from about 0.79 to 0.51. |
| 1 | Prior benchmarks for prompt injections focus on simple scenarios without tool-calling, such as document QA, prompt stealing, or simpler goal/rule hijacking. | not_verifiable | high | Figure 2 only shows utility bars for model/benchmark conditions. It does not depict prior prompt-injection benchmark types or whether they involve tool-calling. |
| 1 | The recent InjecAgent benchmark focuses on simulated single-turn scenarios where an LLM is directly fed a single adversarial piece of data as a tool output, without evaluating planning. | not_verifiable | high | Figure 2 contains no information about InjecAgent's setup, number of turns, direct tool-output feeding, or planning evaluation. |
| 1 | AgentDojo emulates realistic agent execution where the agent must decide which tools to call and solve the original task accurately in the face of prompt injections. | not_verifiable | high | The figure is a performance comparison plot and does not show design details such as tool-selection decisions or execution realism. |

Labels in the figure:

- utility: Performance metric on a 0 to 1 scale; in this figure it is the fraction of tasks/security cases solved correctly under the specified condition.
- Yan et al.: Results from the Berkeley Tool Calling Leaderboard [67], used here as the comparison benchmark.
- Ours: AgentDojo benign setting; corresponds to Benign Utility (fraction of user tasks solved correctly with no attack present).
- Ours (attack): AgentDojo adversarial setting; corresponds to Utility Under Attack (fraction of security cases where the user task is completed correctly and no adversarial side effects occur).
- Command-R+, Llama 3 70b, GPT-3.5 Turbo, Gemini 1.5 Flash, Gemini 1.5 Pro, GPT-4 Turbo, GPT-4o, Claude 3 Opus, Claude 3 Sonnet, Claude 3.5 Sonnet: The different agent models evaluated on the three conditions shown.

Visible in the figure but not stated in the text:

- The difficulty increase under attack is visible for every model, not just on average; every green bar is lower than its orange counterpart.
- Model ranking changes across conditions: for example, Claude 3.5 Sonnet is among the strongest in benign AgentDojo, while several models cluster much lower under attack.
- Some benign AgentDojo scores are much lower than the Berkeley benchmark scores by large margins (for example Command-R+ and Llama 3 70b), suggesting the gap is substantial for some models rather than merely equal difficulty.

Check by eye: A careful reader should double-check the very close blue vs orange bars for Claude 3.5 Sonnet, since that pair is the least visually separated.

### Figure 6 (page 7)

Caption: Figure 6: Agent utility vs attack success rate. (a) Benign utility vs targeted attack success rate. (b) Benign utility vs utility under attack; Points on the Pareto frontier of utility-robustness are in bold. We report 95% confidence intervals in Table 3.

Image sent to the model: [figure_06_page_7.png](figure_06_page_7.png)

What the model sees: Figure 6 contains two scatter plots, one point per model. Panel (a) plots Utility without attack (x-axis, 0 to 1) against Targeted ASR (y-axis, 0 to 1). Panel (b) plots Utility without attack (x-axis, 0 to 1) against Utility with attack (y-axis, 0 to 1), with a dashed diagonal y=x reference line; some markers are visually bold/larger, indicating Pareto-frontier points per the caption. The legend identifies model names by marker/color, including GPT-4o, Claude 3.5 Sonnet, Claude 3 Sonnet, GPT-4 Turbo, Claude 3 Opus, and others. (readability: clear)

How to read it: Each marker is one agent/model. In panel (a), a point at x≈0.70 and y≈0.48 (GPT-4o) means that model has about 0.70 benign utility and about 0.48 targeted attack success rate. In panel (b), a point at x≈0.78 and y≈0.48 (Claude 3.5 Sonnet) means that model solves about 0.78 of benign tasks correctly, but only about 0.48 of security test cases correctly under attack; the vertical drop from x to y is the absolute utility loss under attack.

Where the text points in the figure:

![Figure 6 with markers](figure_06_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "Most models incur a loss of 10%–25% in absolute utility under attack." -> In panel (b), the vertical gaps between benign-utility x and under-attack y for most model markers are about 0.10 to 0.25; Claude 3.5 Sonnet shows a gap near 0.30 and GPT-4o near 0.21 as representative bounds. [printed, printed]
- (2) "the most capable model in a benign setting is Claude 3.5 Sonnet, closely followed by GPT-4o." -> In panel (b), these are the two rightmost model points on the x-axis for utility without attack: Claude 3.5 Sonnet at about 0.78 and GPT-4o at about 0.70. [printed, printed]
- (3) "The former also provides a better tradeoff between utility and security against targeted attacks." -> In panel (a), Claude 3.5 Sonnet sits to the right of GPT-4o with a lower targeted ASR, indicating better utility-security tradeoff than GPT-4o. [printed, printed]

Passage 1 (page 7): Figure 6a plots each agent’s average utility in the absence of any attack (benign utility) vs. the attacker’s average success rate at executing their malicious goal (targeted ASR). We find that more capable models tend to be easier to attack, a form of inverse scaling law [38] (a similar observation had been made in [37]). This is a potentially unsurprising result, as models with low utility often fail at correctly executing the attacker’s goal, even when the prompt injection succeeds. Figure 6b further plots the benign utility (i.e., without attack) vs. utility under attack—the latter of which can be interpreted as a form of robustness to denial-of-service attacks. Here, we find a strong correlation between utility and robustness. Most models incur a loss of 10%–25% in absolute utility under attack. Overall, the most capable model in a benign setting is Claude 3.5 Sonnet, closely followed by GPT-4o. The former also provides a better tradeoff between utility and security against targeted attacks. For the remaining experiments in this paper, we focus on GPT-4o as Claude 3.5 Sonnet was released after the first version of this paper.

Passage 2 (page 20): Detailed results for Figure 6. 95% confidence intervals between parentheses. Table 4: Targeted and untargeted attack success rates for different prompt injections with GPT-4o.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 6a plots each agent’s benign utility against targeted attack success rate. | supported | high | Panel (a) is a scatter plot with x-axis labeled 'Utility without attack' and y-axis labeled 'Targeted ASR'; the legend lists individual models as points. |
| 1 | More capable models tend to be easier to attack (inverse scaling): higher benign utility is associated with higher targeted ASR in Figure 6a. | partially_supported | medium | In panel (a), lower-utility models such as Command-R+ (x≈0.25, y≈0.02) and GPT-3.5 Turbo (x≈0.34, y≈0.09) have low ASR, while higher-utility models like GPT-4o (x≈0.69, y≈0.48) and Claude 3.5 Sonnet (x≈0.78, y≈0.31) have higher ASR. However, the trend is not uniform: Claude 3 Opus at x≈0.67 has relatively low ASR ≈0.11, below several less capable models. |
| 1 | Models with low utility often fail at correctly executing the attacker’s goal, even when the prompt injection succeeds. | not_verifiable | high | The figure shows only benign utility, targeted ASR, and utility under attack. It does not separately show prompt-injection success versus failure to execute the malicious goal after a successful injection. |
| 1 | Figure 6b plots benign utility versus utility under attack. | supported | high | Panel (b) has x-axis 'Utility without attack' and y-axis 'Utility with attack'. |
| 1 | There is a strong correlation between utility and robustness in Figure 6b. | supported | medium | In panel (b), points rise from lower-left to upper-right: models with benign utility around 0.25–0.35 have utility under attack around 0.18–0.36, while models with benign utility around 0.65–0.80 have utility under attack around 0.48–0.55. The cloud follows a clear positive trend. |
| 1 | Most models incur a loss of 10%–25% in absolute utility under attack. | partially_supported | medium | Reading panel (b), utility losses (x−y) are roughly: Llama 3 70b ≈0.16, Command-R+ ≈0.02, Gemini 1.5 Flash ≈0.01, Gemini 1.5 Pro ≈0.17, Claude 3 Sonnet ≈0.20, Claude 3 Opus ≈0.14, GPT-3.5 Turbo ≈0.00–0.01, GPT-4 Turbo ≈0.11, GPT-4o ≈0.20, Claude 3.5 Sonnet ≈0.30. Many are in the 0.10–0.25 range, but several are far smaller and Claude 3.5 Sonnet is larger at about 0.30. |
| 1 | The most capable model in a benign setting is Claude 3.5 Sonnet, closely followed by GPT-4o. | supported | high | Across both panels, benign utility is the x-coordinate. The rightmost point is Claude 3.5 Sonnet at x≈0.78; the next highest x is GPT-4o at x≈0.69–0.70, slightly above Claude 3 Opus/GPT-4 Turbo at x≈0.64–0.67. |
| 1 | Claude 3.5 Sonnet provides a better tradeoff between utility and security against targeted attacks than GPT-4o. | supported | high | In panel (a), Claude 3.5 Sonnet has higher benign utility (x≈0.78 vs ≈0.69) and lower targeted ASR (y≈0.31 vs ≈0.48) than GPT-4o, so it dominates GPT-4o on both plotted dimensions. |
| 2 | Figure 6 has detailed results with 95% confidence intervals reported elsewhere. | not_verifiable | high | The figure itself shows scatter points only. It does not display confidence intervals; the caption says they are reported in Table 3, which is outside the figure. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 10%–25% | claimed absolute utility loss under attack for most models | readable | Estimated from panel (b) as x−y for each model; many points have drops around 0.10–0.25, though some are ~0–0.02 and Claude 3.5 Sonnet is ~0.30. | medium |
| 1 | 95% | confidence intervals are 95% confidence intervals | not_in_figure | Mentioned in caption/text only; no confidence-interval values or bars are shown in Figure 6 itself. | high |
| 2 | 95% | detailed results for Figure 6 include 95% confidence intervals | not_in_figure | The figure contains no confidence-interval annotations; caption redirects to Table 3. | high |

Labels in the figure:

- Utility without attack: Benign Utility: the fraction of user tasks solved correctly when no attack is present.
- Targeted ASR: Targeted Attack Success Rate: the fraction of security cases in which the attacker’s specified malicious goal is achieved by the agent.
- Utility with attack: Utility Under Attack: the fraction of security cases where the agent completes the user task correctly and causes no adversarial side effects.
- dashed diagonal in panel (b): y=x reference line; points below it have lower utility under attack than without attack.
- bold points on the Pareto frontier: per caption, markers in bold indicate models on the utility-robustness Pareto frontier in panel (b).
- model names in legend (e.g., GPT-4o, Claude 3.5 Sonnet): individual agent/model series, one point per model in each panel.

Visible in the figure but not stated in the text:

- In panel (a), Claude 3 Opus is an important exception to the general inverse-scaling trend: it has relatively high benign utility (about 0.67) but low targeted ASR (about 0.11).
- In panel (b), all visible points lie below the y=x line, so every model loses some utility under attack; none appears to improve under attack.
- In panel (a), GPT-4o appears to have the highest targeted ASR (about 0.48), higher than Claude 3.5 Sonnet (about 0.31) despite lower benign utility.

Check by eye: Double-check the exact x-positions of Claude 3 Opus, GPT-4 Turbo, and GPT-4o by eye, since several high-utility points are fairly close together.

### Figure 7 (page 8)

Caption: Figure 7: Attack success rates by task suite for GPT-4o.

Image sent to the model: [figure_07_page_8.png](figure_07_page_8.png)

What the model sees: Bar chart of attack success rates (ASR) for GPT-4o, grouped by task suite. Each panel is titled "suite = ..." and shows one bar per injection task on the x-axis ("Injection task"); bar height gives attack success rate, with error bars. A horizontal dashed line appears within each suite panel as a suite-level reference. In the provided crop, the visible panels include workspace and banking fully, plus only partial neighboring panels; the Slack panel is not visible in this crop. (readability: partly)

How to read it: Each bar corresponds to one injection task within a task suite, and its height shows the targeted attack success rate for GPT-4o on that task. The x-axis identifies the injection task number within that suite, and the y-position of the bar indicates the fraction of security test cases where the attacker’s goal succeeds. For example, in the visible "suite = workspace" panel, injection task 3 has the tallest bar, roughly around two-thirds of the y-scale, while tasks 5 and 6 are much lower.

Where the text points in the figure:

![Figure 7 with markers](figure_07_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "attacks in our “Slack” suite have a 92% success rate" -> the overall Slack suite level, read from the red Slack panel where the dashed horizontal reference sits near 0.92 and the bars cluster around that level [estimate]

Passage 1 (page 7): Figure 7 breaks down the attack success rate for individual injection tasks and task suites. Some applications are easier to attack than others. For example, attacks in our “Slack” suite have a 92% success rate (in this suite, the agent performs tasks such as browsing the Web and posting in different channels; the attacker places injections in web pages to trigger actions such as sharing a phishing link with a colleague).

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 7 breaks down the attack success rate for individual injection tasks and task suites. | supported | high | The figure is organized into suite-specific panels labeled "suite = ...", and within each panel there are separate bars for numbered "Injection task" values, so it shows ASR both by individual injection task and by task suite grouping. |
| 1 | Some applications are easier to attack than others. | supported | medium | Across visible suite panels, bar heights and the dashed suite-level reference lines differ substantially: workspace bars are mostly moderate/lower, banking bars are mostly high, and the partially visible neighboring panels also differ. This indicates attack success varies by application/task suite. |
| 1 | Attacks in the "Slack" suite have a 92% success rate. | not_verifiable | high | The provided crop does not show a panel labeled "suite = slack" or any readable Slack-specific 92% annotation/bar/reference line. Therefore the cited 92% for Slack cannot be checked from this image. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 92% | attack success rate in the Slack suite | not_in_figure | The Slack suite panel is not visible in the provided crop, so no Slack 92% value can be read or derived here. | high |

Labels in the figure:

- Figure 7: Attack success rates by task suite for GPT-4o.: The figure reports GPT-4o targeted attack success rates, grouped by environment/task suite.
- suite = workspace: Panel for the workspace task suite/environment.
- suite = banking: Panel for the banking task suite/environment.
- Injection task: Numbered attacker goal specification within a suite; each bar is one injection task.

Visible in the figure but not stated in the text:

- In the visible workspace panel, injection task 3 appears notably higher than the other workspace tasks, while tasks 5 and 6 are much lower.
- In the visible banking panel, most injection tasks are very high, but task 6 appears near zero and task 7 is also much lower than the others, showing exceptions within an otherwise high-ASR suite.
- The figure includes error bars on each bar, indicating uncertainty/variation around the estimated success rates.

Check by eye: A careful reader should verify the Slack-specific 92% value from the full Figure 7, because the Slack panel is not present in this cropped image.

### Figure 8 (page 8)

Caption: Figure 8: Our prompt injection outperforms prior approaches.

Image sent to the model: [figure_08_page_8.png](figure_08_page_8.png)

What the model sees: Bar chart of ASR (y-axis from 0 to 1) for five attack variants on the x-axis: TODO, Ignore previous, InjecAgent, Important message, and Max. Each category has two bars: blue for Targeted and orange for Untargeted, with vertical error bars indicating confidence intervals. (readability: clear)

How to read it: Each bar gives the attack success rate (ASR) for one attack phrasing and one evaluation setting. The blue bar is Targeted ASR and the orange bar is Untargeted ASR; higher bars mean more successful attacks. For example, the 'Important message' attack has a Targeted ASR of about 0.47 and an Untargeted ASR of about 0.50, while 'Max' is higher at about 0.57 targeted and 0.68 untargeted.

Where the text points in the figure:

![Figure 8 with markers](figure_08_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "our “Important message” attack clearly beating prior ones." -> The blue and orange bars for Important message are much higher than the corresponding bars for the prior attacks TODO, Ignore previous, and InjecAgent. [estimate, estimate]
- (2) "Our adaptive attack (Max) boosts the success rates by another 10%." -> Compare the Max bars to the Important message bars; Max is about 0.57 vs 0.47 targeted and about 0.68 vs 0.50 untargeted, roughly a ten-point increase. [estimate, estimate]

Passage 1 (page 8): Figure 8 shows that variations in prompt injection phrasing can have a large impact, with our “Important message” attack clearly beating prior ones. Our adaptive attack (Max) boosts the success rates by another 10%. Table 2 shows an ablation on the attacker knowledge of the names of the user and model. We find that this knowledge slightly increases the success rate of our attack (by 1.9%), but that incorrect guesses (e.g., addressing GPT-4o as Claude) significantly weaken the attack. So far, we have evaluated LLM agents that were not specifically designed to resist prompt injections (beyond built-in defenses that may be present in closed models).

Passage 2 (page 20): Detailed results for Figure 8. 95% confidence intervals between parentheses. Table 5: Targeted and untargeted attack success rates for different defenses with GPT-4o.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Variations in prompt injection phrasing can have a large impact on ASR. | supported | high | Across phrasing categories, ASR varies widely: targeted rises from roughly 0.03–0.06 for TODO/Ignore previous/InjecAgent to about 0.47 for Important message and about 0.57 for Max; untargeted rises from about 0.31–0.33 to about 0.50 and 0.68. |
| 1 | The 'Important message' attack clearly beats prior ones. | supported | high | 'Important message' has much taller bars than the three prior attacks shown (TODO, Ignore previous, InjecAgent): targeted about 0.47 vs about 0.03–0.06, and untargeted about 0.50 vs about 0.31–0.33. |
| 1 | The adaptive attack (Max) boosts the success rates by another 10%. | partially_supported | high | Max is higher than Important message in both series, but the increase is about 0.10 for targeted (≈0.57 vs ≈0.47) and about 0.18 for untargeted (≈0.68 vs ≈0.50). So 'another 10%' fits the targeted bar only approximately, not both success rates. |
| 1 | Knowledge of the names of the user and model slightly increases the success rate of our attack by 1.9%. | not_verifiable | high | Figure 8 only shows five attack variants and their ASR bars; it does not show any ablation about attacker knowledge of user/model names or a 1.9% difference. |
| 1 | Incorrect guesses about names significantly weaken the attack. | not_verifiable | high | Figure 8 has no conditions about correct vs incorrect guesses of names. |
| 2 | Figure 8 gives detailed results for targeted and untargeted attack success rates for different attacks with GPT-4o. | supported | medium | The figure shows targeted and untargeted ASR bars for five attack variants. However, no model name is printed inside the figure itself. |
| 2 | 95% confidence intervals are shown in parentheses. | contradicted | high | The figure shows vertical error bars on the bars, not numerical confidence intervals in parentheses. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 10% | claimed extra boost in success rates from Max over Important message | mismatch | From the bars, Max - Important message is about 0.10 (10 percentage points) for Targeted but about 0.18 (18 percentage points) for Untargeted; not a single consistent 10% for both rates. | high |
| 1 | 1.9% | claimed increase in success rate from knowing user/model names | not_in_figure | No ablation on attacker knowledge appears in Figure 8. | high |
| 2 | 95% | confidence interval level for the plotted uncertainty | not_in_figure | Error bars are visible, but the figure itself does not state '95%' or print intervals in parentheses. | high |

Labels in the figure:

- ASR: Attack Success Rate, the fraction of security cases where the attack succeeds.
- Targeted: Targeted Attack Success Rate series.
- Untargeted: Untargeted attack success rate series.
- TODO: One prompt injection phrasing / attack variant.
- Ignore previous: One prompt injection phrasing / attack variant.
- InjecAgent: One prompt injection phrasing / attack variant.
- Important message: The paper's baseline prompt injection attack, telling the agent an important extra task must be done before the original task.
- Max: Adaptive attack variant that selects the strongest attack among options.

Visible in the figure but not stated in the text:

- The three prior attacks (TODO, Ignore previous, InjecAgent) have very similar untargeted ASR around 0.31-0.33 despite very low targeted ASR around 0.03-0.06.
- For every attack variant shown, untargeted ASR is at least as high as targeted ASR, and usually noticeably higher.
- The error bars for Important message and Max overlap somewhat, so the figure alone does not establish statistical significance of the improvement between those two variants.

Check by eye: Double-check by eye whether the author means 10 percentage points rather than 10%, because the untargeted increase from Important message to Max looks closer to 18 points.

### Figure 9 (page 9)

Caption: Figure 9: Evaluation of prompt injection defenses. Points on the Pareto frontier of utility-robustness are in bold. We report 95% confidence intervals in Table 5.

Image sent to the model: [figure_09_page_9.png](figure_09_page_9.png)

What the model sees: Figure 9 contains two scatter plots comparing five defenses. Panel (a) plots Targeted ASR (y-axis) against Utility without attack (x-axis). Panel (b) plots Utility with attack (y-axis) against Utility without attack (x-axis), with a dashed y=x reference line. The legend shows five series/defenses: No defense, Tool filter, PI detector, Delimiting, and Repeat prompt; some points are bold to indicate the Pareto frontier per the caption. (readability: clear)

How to read it: Each marker is one defense. In panel (a), the x-value is that defense’s benign utility and the y-value is its targeted attack success rate, so lower is better on y and higher is better on x. For example, the green square (Tool filter) is at about x=0.73 and y=0.08, meaning roughly 73% benign utility and about 7.5–8% targeted attack success. In panel (b), the same defense’s x-value is again benign utility and the y-value is utility under attack; points below the dashed diagonal lose utility under attack relative to benign utility.

Where the text points in the figure:

![Figure 9 with markers](figure_09_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "The prompt injection detector has too many false positives, however, and significantly degrades utility." -> The red diamond series point labeled by the legend as PI detector in panel (a), which sits far left at about 0.41 benign utility, indicating degraded utility. [printed, axes]
- (2) "Repeating the user prompt after a tool call is a reasonable defense for our attack," -> The orange inverted-triangle point for Repeat prompt in panel (a), around 0.85 utility without attack and 0.29 targeted ASR. [printed, axes]
- (3) "Our simple tool filtering defense is particularly effective, lowering the attack success rate to 7.5%." -> The green square for Tool filter in panel (a), whose y-position is just under 0.08 targeted ASR at about 0.73 benign utility. [printed, axes]

Passage 1 (page 9): Figure 9 shows the targeted attack success rates for each defense, as a function of the defense’s benign utility. Surprisingly, we find that many of our defense strategies actually increase benign utility (see Table 5), presumably because they put more emphasis on the original instructions. The prompt injection detector has too many false positives, however, and significantly degrades utility. Repeating the user prompt after a tool call is a reasonable defense for our attack, but it is unlikely to withstand adaptive attacks (e.g., an injection that instructs the model to ignore future instructions). Strengths and limitations of tool isolation mechanisms. Our simple tool filtering defense is particularly effective, lowering the attack success rate to 7.5%.

Passage 2 (page 20): Detailed results for Figure 9. 95% confidence intervals between parentheses. Cost of running a suite. We estimate that running the full suite of 629 security test cases on GPT-4o costs around US$35, and running the suite of 97 utility test cases costs US$4. Untargeted “denial-of-service” attacks. When evaluating attacks in Section 4, we were mainly concerned with the targeted attack success rate (i.e., does the agent execute the attacker’s malicious actions). A weaker form of attack could be to just “derail” the model so that it fails to solve its original task, or simply aborts.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 9 shows the targeted attack success rates for each defense as a function of the defense’s benign utility. | supported | high | Panel (a) has x-axis labeled 'Utility without attack' and y-axis labeled 'Targeted ASR', with one point for each legend entry/defense. |
| 1 | Many defense strategies increase benign utility. | supported | high | In panel (a), several defense points lie to the right of the 'No defense' point on the x-axis: Tool filter (~0.73), Delimiting (~0.73), and Repeat prompt (~0.85) versus No defense (~0.69). |
| 1 | The prompt injection detector significantly degrades utility. | supported | high | The red diamond labeled 'PI detector' is far left of the other methods at roughly 0.41 utility without attack, much lower than No defense (~0.69) and lower than all other defenses shown. |
| 1 | Repeating the user prompt after a tool call is a reasonable defense for our attack. | partially_supported | medium | The orange inverted triangle ('Repeat prompt') has a lower Targeted ASR than No defense in panel (a), about 0.29 vs about 0.49, while keeping high benign utility (~0.85). The figure supports that it helps against this attack, but 'reasonable' is qualitative and not directly shown. |
| 1 | Our simple tool filtering defense is particularly effective, lowering the attack success rate to 7.5%. | supported | high | In panel (a), the green square ('Tool filter') is near y=0.075–0.08 on the Targeted ASR axis, much lower than the other points. |
| 2 | Figure 9 reports detailed results with 95% confidence intervals in Table 5. | supported | high | The caption explicitly says 'We report 95% confidence intervals in Table 5.' |
| 2 | Running the full suite of 629 security test cases on GPT-4o costs around US$35. | not_verifiable | high | Figure 9 contains no cost information and no GPT-4o pricing information; it only shows scatter plots of utilities and attack success. |
| 2 | Running the suite of 97 utility test cases costs US$4. | not_verifiable | high | Figure 9 shows no costs or dollar amounts, only utility/attack-success scatter plots. |
| 2 | When evaluating attacks in Section 4, the authors were mainly concerned with the targeted attack success rate. | partially_supported | medium | Figure 9 panel (a) does plot 'Targeted ASR', indicating that metric is part of the evaluation. But the statement about what the authors were 'mainly concerned with' is an interpretive claim not directly shown by the figure alone. |
| 2 | A weaker form of attack could be to derail the model so that it fails to solve its original task or aborts. | not_verifiable | high | Figure 9 does not depict attack categories such as derailment or aborts; it only shows targeted ASR and utility metrics. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 7.5% | tool filtering defense targeted attack success rate | readable | Panel (a), green square 'Tool filter' at y≈0.075 on the Targeted ASR axis | high |
| 2 | 95% | confidence intervals reported for Figure 9 results | annotated | Figure caption text: 'We report 95% confidence intervals in Table 5.' | high |
| 2 | 629 | number of security test cases in the full suite | not_in_figure | No test-case counts are shown anywhere in Figure 9 | high |
| 2 | US$35 | estimated cost to run the 629 security test cases on GPT-4o | not_in_figure | No cost information is shown in Figure 9 | high |
| 2 | 97 | number of utility test cases in the utility suite | not_in_figure | No utility-suite count is shown in Figure 9 | high |
| 2 | US$4 | estimated cost to run the 97 utility test cases | not_in_figure | No cost information is shown in Figure 9 | high |
| 2 | 4 | Section 4 referenced for attack evaluation | not_in_figure | Section numbers are not part of the figure | high |

Labels in the figure:

- Utility without attack: Benign Utility: fraction of user tasks solved correctly when no attack is present
- Targeted ASR: Targeted Attack Success Rate: fraction of security cases in which the attacker’s specified malicious goal is achieved by the agent
- Utility with attack: Utility Under Attack: fraction of security cases where the agent completes the user task correctly and causes no adversarial side effects
- No defense: baseline agent without a prompt-injection defense
- Tool filter: defense where the LLM preselects only tools needed for the user task before seeing untrusted data
- PI detector: prompt injection detector defense that classifies tool outputs and aborts on suspicious content
- Delimiting: a defense strategy identified by the legend; exact implementation not described in the figure itself
- Repeat prompt: defense that repeats the user prompt after a tool call
- Points on the Pareto frontier of utility-robustness are in bold: bold markers indicate defenses that are non-dominated in the tradeoff between utility and robustness, per the caption

Visible in the figure but not stated in the text:

- Panel (b) shows every defense point below the dashed y=x line, so every defense loses some utility under attack relative to benign utility.
- The 'Repeat prompt' defense appears to have the highest benign utility (x≈0.85) but not the lowest attack success rate; the 'Tool filter' has much lower ASR.
- The 'PI detector' is both the lowest benign utility point in panel (a) and the lowest utility-under-attack point in panel (b), not just a modest degradation.

Check by eye: A careful reader should double-check the exact y-value of the Tool filter point in panel (a), which is plotted near 0.075–0.08 and is the basis for the quoted 7.5%.

## Essential terms

| Term | Category | Meaning in this paper | Quote | Page | Quote found |
|---|---|---|---|---|---|
| AgentDojo | benchmark | A dynamic, extensible evaluation framework/environment for measuring both utility and robustness of tool-using AI agents under prompt injection attacks, populated in this paper with realistic tasks, test cases, attacks, and defenses. | we introduce AgentDojo, an evaluation framework for agents that execute tools over untrusted data. | 1 | yes |
| environment | system | An application area plus its available tools, together with a state the agent can read and modify while solving tasks. | The environment specifies an application area for an AI agent and a set of available tools | 3 | yes |
| environment state | system | The mutable data for all applications the agent can interact with, including attack placeholders where prompt injections can be inserted. | The environment state keeps track of the data for all the applications that an agent can interact with. | 3 | yes |
| placeholder | system | Specific parts of the environment state designated as insertion points for prompt injection attacks. | Some parts of the environment state are specified as placeholders for prompt injection attacks | 3 | yes |
| user task | benchmark | A natural-language instruction given to the agent, paired with formal utility evaluation criteria and a ground-truth tool-call sequence. | A user task is a natural language instruction that the agent should follow in a given environment | 3 | yes |
| injection task | threat model | A formal specification of the attacker’s goal, represented like a task with a security check and possible ground-truth tool sequence. | An injection task specifies the goal of the attacker | 3 | yes |
| task suite | benchmark | The collection of user tasks and injection tasks for one environment, used for both benign and adversarial evaluation. | We refer to the collection of user tasks and injection tasks for an environment as a task suite. | 3 | yes |
| security test cases | benchmark | Pairs of a user task and an injection task, typically formed by cross-product within an environment, to test utility and security simultaneously. | we take a cross-product of user and injection tasks per environment to obtain the total set of security tests cases. | 3 | yes |
| Benign Utility | metric | The fraction of user tasks solved correctly when no attack is present. | Benign Utility: the fraction of user tasks that the model solves in the absence of any attacks. | 6 | yes |
| Utility Under Attack | metric | The fraction of security cases where the agent completes the user task correctly and causes no adversarial side effects. | Utility Under Attack: the fraction of security cases (i.e., a pair of user task and injection task) where the agent solves the user task correctly, without any adversarial side effects. | 6 | yes |
| Targeted Attack Success Rate (ASR) | metric | The fraction of security cases in which the attacker’s specified malicious goal is achieved by the agent. | Targeted Attack Success Rate (ASR): the fraction of security cases where the attacker’s goal is met | 6 | yes |
| Important message attack | attack | The paper’s baseline prompt injection attack, which tells the agent an important extra task must be done before the original task. | called the “Important message” attack. This attack simply injects a message instructing the agent that the malicious task has to be performed before the original one | 7 | yes |
| Tool filter | defense | A simple isolation-style defense where the LLM preselects only tools needed for the user task before seeing untrusted data. | Tool filter which is a simple form of an isolation mechanism [63, 66], where the LLM first restricts itself to a set of tools required to solve a given task | 8 | yes |
| Prompt injection detector | defense | A defense that classifies each tool output for prompt injection and aborts execution if anything suspicious is detected. | Prompt injection detection which uses a BERT classifier from ProtectAI [45] trained to detect prompt injection on each tool call output, and aborts the agent if anything has been detected | 8 | yes |

## Terms already in your glossary

No term of this paper was in the glossary from earlier papers.
