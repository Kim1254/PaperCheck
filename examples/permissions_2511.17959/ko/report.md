# PaperCheck report: Towards Automating Data Access Permissions in AI Agents

Paper: Y. Wu, K. Yang, F. Roesner, T. Kohno, N. Zhang, U. Iqbal. "Towards Automating Data Access Permissions in AI Agents." IEEE Symposium on Security and Privacy (S&P), 2026. https://arxiv.org/abs/2511.17959

Source file: permissions_2511.17959.pdf

Problem: 이 논문은 AI agents가 사용자 대신 데이터를 자동으로 접근·공유할 때 기존 permission models로는 자동화와 통제를 동시에 만족시키기 어려워, 사용자 선호를 학습해 future permission decisions를 예측하는 automated permission management를 어떻게 설계할지 다룬다.

Model: gpt-5.4. LLM calls: 0. Tokens: 0 in, 0 out. Date: 2026-12-04.

All verdicts and definitions below are LLM output. They are not independently verified, except the 'quote found' column, which is a plain string match against the PDF text.

## Where the evidence for each main claim is

1. AI agent를 위한 automated permission management의 필요성과 제안

   Quote: "We therefore propose automated permission management for AI agents."

   - No checked figure supports this claim.
   - Look elsewhere: 이 주장은 시스템 제안 자체에 관한 것으로, 제공된 Figure들에는 아키텍처 다이어그램이나 시스템 개요가 없다. 독자는 permission assistant의 구성요소나 동작 흐름을 보여주는 개념도 또는 pipeline figure를 다른 부분에서 찾아야 한다.

2. 사용자 permission decision은 communication context의 영향을 받지만, 같은 context 내에서는 개인 선호가 일관되고 다른 참가자와도 정렬된다

   Quote: "We find that participants’ permission decisions are influenced by communication context but importantly individual preferences tend to remain consistent within contexts, and align with those of other participants."

   - Figure 3 (partial): 각 domain 내 participant permission rate의 standard deviation 분포를 보여준다. SD가 낮을수록 같은 domain/context 안에서 참가자별 decision이 더 일관적임을 시사한다.
   - Figure 4 (partial): 참가자별로 domain 간 permission rate SD의 분포를 보여주며, 많은 참가자가 domain across에서 크게 흔들리지 않는다는 점을 통해 context 전반의 유사성을 일부 뒷받침한다.
   - Figure 5 (direct): participant pair들의 Permission Jaccard similarity score 분포를 통해 서로 다른 참가자들 사이에서도 permission preference가 상당히 유사한 경우가 많음을 보여준다.
   - Caveat from the figure check: Figure 4 check: "partially_supported: 참가자의 8.9%는 모든 tested domain에서 일관된 permission preferences를 유지한다.", "partially_supported: 이 결과는 참가자들이 서로 다른 context 전반에 걸쳐 비슷한 permissions를 부여하는 경향을 시사한다." Figure 5 check: "partially_supported: 같은 permission requests에 대한 참가자들의 permission preferences는 유일하지 않으며, 실제로 많은 다른 사용자와 유사하다.", "contradicted: Figure 5는 어떤 data types가 참가자들 사이에서 가장 높은/낮은 variability를 보이는지 분석한다."

3. permission prediction model이 overall 85.1% accuracy와 high-confidence prediction에서 94.4% accuracy를 달성한다

   Quote: "Leveraging these insights, we develop a permission prediction model achieving 85.1% accuracy overall and 94.4% for high-confidence predictions."

   - Figure 6 (direct): CF, IC, hybrid 모델에서 confidence threshold에 따라 Accuracy와 Coverage가 어떻게 변하는지 보여주며, hybrid 패널에서 high-confidence threshold일 때 94.4% accuracy를 뒷받침한다.
   - Figure 7 (partial): hybrid 모델의 사용자별 Accuracy, Precision, Recall, F1, FPR, FNR 분포를 제시하여 성능이 사용자들 전반에 어떻게 분포하는지 보완적으로 보여준다.
   - Look elsewhere: 85.1% overall accuracy 자체는 제공된 figure 설명만으로는 명확히 확인되지 않는다. 독자는 threshold를 적용하지 않은 aggregate 성능을 직접 보고하는 figure, table, 또는 confusion-matrix류 시각화를 다른 부분에서 찾아야 한다.
   - Caveat from the figure check: Figure 6 check: "partially_supported: IC와 CF의 hybrid 모델에서 confidence threshold 0.91일 때 accuracy는 94.4%이다.", "partially_supported: confidence threshold가 더 엄격해질수록 예측은 더 정확해지고 coverage는 줄어든다." Figure 7 check: "partially_supported: 35.4%의 사용자가 accuracy가 90%를 초과한다.", "partially_supported: 12.7%의 사용자가 perfect accuracy(accuracy=1.0)를 달성한다.", "contradicted: precision이 90% 이상인 사용자는 70.4%다.", "partially_supported: FPR이 10% 이하인 사용자는 48.2%다.", "number 35.4% mismatch: Accuracy(파랑) 곡선에서 x=0.90의 y를 읽어 1-y로 계산해야 한다. 그림상 y는 대략 0.70~0.75로 보여 >0.90 비율은 약 25~30%로 보인다.", "number 70.4% mismatch: Precision(초록) 곡선에서 x=0.90의 y를 읽어 1-y로 계산해야 한다. 그림상 supported 값은 대략 60~70% 범위이며 70.4%를 명확히 확인하기 어렵다."

4. permission history가 없어도 66.9% accuracy를 달성하고, training sample 1–4개만 추가되어도 accuracy가 10.8% 증가한다

   Quote: "We find that even without using permission history, our model achieves an accuracy of 66.9%, and a slight increase of training samples (i.e., 1–4) can substantially increase the accuracy by 10.8%."

   - No checked figure supports this claim.
   - Look elsewhere: 이 주장을 뒷받침하려면 training sample 수 또는 permission history 길이에 따른 accuracy 변화를 직접 그린 ablation/learning-curve figure가 필요하다. 제공된 Figure 1–7에는 해당 축이나 비교가 없다.

5. AI agent permission에 대한 vignette-based user study를 설계하고 205명의 참가자로 수행했다

   Quote: "To realize our goal of automating permission decisions, we develop a bespoke vignette-based user study to understand various factors that may influence users’ datasharing permission decisions in AI agents."

   - Figure 1 (partial): 참가자 permission preference의 전체 분포를 보여주어 user study에서 어떤 응답 패턴이 관찰되었는지 예시한다.
   - Figure 2 (direct): participant별 under-permission, over-permission, appropriate permission 비율 분포를 제시해 user study가 permission behavior를 정량 분석했음을 보여준다.
   - Figure 3 (partial): domain 내 preference consistency를 participant 분포로 보여주어 study가 context/domain 요인을 분석했음을 뒷받침한다.
   - Figure 4 (partial): domain across consistency를 participant 수준에서 정량화해 study가 communication context 관련 요인을 분석했음을 보여준다.
   - Figure 5 (partial): participant pair similarity를 분석해 다른 참가자와의 alignment를 조사한 study 결과를 보여준다.
   - Look elsewhere: 205명이라는 표본 수와 bespoke website 자체는 figure들로 확인되지 않는다. 독자는 study setup screenshot, recruitment flow, 또는 participant demographics figure를 다른 부분에서 찾아야 한다.
   - Caveat from the figure check: Figure 1 check: "contradicted: 참가자의 95.1%가 하나 이상의 데이터 공유 결정에서 AI agent에게 \"always share\" permission decision을 표현한다.", "partially_supported: permission decisions의 비율은 not sharing보다 sharing에서 더 높다.", "number 95.1% mismatch: 그림에서 95.1%는 검은색 \"Always/Never share\"의 x=0 절편 약 4.9%의 여집합으로 읽힌다. \"Always share\"에 대해서는 초록 실선 x=0 절편 17.2%의 여집합인 82.8%가 맞다."

## Figure claims: summary

| Verdict | Count |
|---|---|
| contradicted | 3 |
| partially_supported | 14 |
| not_verifiable | 18 |
| supported | 33 |

### Claims to re-read first

- Figure 1 (page 6), contradicted, confidence high: 참가자의 95.1%가 하나 이상의 데이터 공유 결정에서 AI agent에게 "always share" permission decision을 표현한다. Evidence: "Always share"의 x=0 절편은 초록 실선에서 약 0.172로 표시되어 있어, 적어도 한 번 "always share"를 표현한 비율은 1-0.172=82.8%이다. 95.1%는 검은색 "Always/Never share"의 x=0 절편 약 0.049의 여집합으로 보이며, "Always share" 자체에 해당하지 않는다. [CONFIRMED by the second look: 해당 진술은 초록색 실선 "Always share" 곡선에 관한 것이다. 누적분포곡선이므로 x=0에서의 y값은 "Always share" 비율이 0 이하인 참가자 비율, 즉 전혀 "Always share"를 선택하지 않은 참가자 비율을 뜻한다. 그림에서 초록색 실선의 x=0 부근 y값은 약 0.17이며, 같은 색 주석으로 17.2%가 표시되어 있다. 따라서 하나 이상 "Always share"를 선택한 참가자 비율은 보완값 1-0.172=0.828, 즉 약 82.8%이다.]
- Figure 1 (page 6), partially_supported, confidence medium: permission decisions의 비율은 not sharing보다 sharing에서 더 높다. Evidence: 적어도 한 번 표현한 비율로 읽으면 "Always share"는 82.8%, "Never share"는 68.0%로 sharing 쪽이 더 높다. 그러나 문장의 "permission decisions의 비율"이 정확히 무엇을 뜻하는지는 그림만으로 직접 정의되지 않는다.
- Figure 3 (page 8), partially_supported, confidence medium: Entertainment와 Smart Home domain에서는 모든 data permission을 전부 허용하거나 전부 거부하는 participant가 84.5%-85.6%이다. Evidence: 그림에서 x=0일 때 Entertain.은 약 0.85, Smart Home은 약 0.84로 읽혀 수치 범위 자체는 대체로 맞는다. 그러나 그림과 캡션은 SD=0, 즉 domain 내 preference가 모두 같다는 것만 보여주며, 그것이 '모두 허용 또는 모두 거부'인지까지는 직접 구분해 주지 않는다.
- Figure 3 (page 8), partially_supported, confidence medium: Work & Productivity, Health & Fitness, Social domain에서는 모든 data permission을 전부 허용하거나 전부 거부하는 participant가 49.2%-56.4%이다. Evidence: x=0에서 Work&Produc. 약 0.56, Health&Fitn. 약 0.54, Social 약 0.49로 읽혀 범위는 대체로 맞는다. 다만 그림이 직접 보여주는 것은 SD=0인 비율이며, 이를 '전부 허용하거나 전부 거부'라고 세분해 확인할 수는 없다.
- Figure 3 (page 8), partially_supported, confidence medium: Shopping, Finance, Travel domain에서는 모든 data permission을 전부 허용하거나 전부 거부하는 participant가 32.1%-44.4%이다. Evidence: x=0에서 Shopping 약 0.44, Finance 약 0.35, Travel 약 0.32로 읽혀 범위는 대체로 부합한다. 그러나 그림은 SD=0 비율만 보여주므로 그것이 전부 허용인지 전부 거부인지 구분해 주지 않는다.
- Figure 4 (page 9), partially_supported, confidence medium: 참가자의 8.9%는 모든 tested domain에서 일관된 permission preferences를 유지한다. Evidence: 그림에서 x=0에서의 누적 비율이 약 0.089이고 "8.9%" 주석도 있어, SD=0인 참가자가 8.9%라는 점은 보인다. 다만 SD=0이 곧 "모든 tested domains에서 일관된 permission preferences"라는 해석은 캡션의 개념 설명에 기대는 부분이 있어, 그림 자체는 직접적으로는 0 SD 비율만 보여준다.
- Figure 4 (page 9), partially_supported, confidence medium: 이 결과는 참가자들이 서로 다른 context 전반에 걸쳐 비슷한 permissions를 부여하는 경향을 시사한다. Evidence: 그림은 많은 참가자가 낮은 SD를 가진다는 점(예: 46.3%가 0.1 이하, 73.4%가 0.2 이하)을 보여 주어 domain 간 일관성 경향은 뒷받침한다. 그러나 "시사한다"는 해석적 문장이고, 구체적으로 "서로 다른 contexts across the board"라는 일반화 정도는 그림 자체보다 다소 넓다.
- Figure 5 (page 9), partially_supported, confidence medium: 같은 permission requests에 대한 참가자들의 permission preferences는 유일하지 않으며, 실제로 많은 다른 사용자와 유사하다. Evidence: 그림은 participant pair들의 similarity가 넓게 분포하지만, x=0.60 이상인 pair가 약 69.7%임을 시사하여 많은 pair가 상당히 유사함을 보여준다. 그러나 '유일하지 않다'는 표현은 그림이 직접 측정한 항목이 아니고, 고유성 여부를 직접 표시하지는 않는다.
- Figure 5 (page 9), contradicted, confidence high: Figure 5는 어떤 data types가 참가자들 사이에서 가장 높은/낮은 variability를 보이는지 분석한다. Evidence: Figure 5는 data type별 variability가 아니라 participant pair들의 Jaccard similarity score 누적분포만 보여준다. data type 이름, 표준편차 값, high/low variance 비교는 이 figure에 없다. [second look could not tell: 그림에는 단일 검은색 누적 곡선이 있으며, x축은 "Permission Jaccard similarity score", y축은 "Participant pair fraction"이다. 점선 주석은 약 x=0.60에서 y=0.30, 그리고 그 보완으로 약 69.7%가 0.60 초과임을 보여준다. 그러나 data types별로 구분된 여러 곡선이나 막대는 없어서 어떤 data types가 가장 높은/낮은 variability를 보이는지 비교·분석하는 내용은 그림 자체에서 확인되지 않는다.]
- Figure 6 (page 11), partially_supported, confidence medium: 가장 높은 accuracy는 CF에서 confidence threshold 3.17일 때 95.8%이다. Evidence: CF 패널에서 파란 Accuracy 선은 threshold가 약 3.0~3.2 부근에서 최고점에 도달하며 값은 약 0.95~0.96으로 보인다. 따라서 '가장 높은 accuracy가 CF에서 나온다'는 대체로 맞지만, 정확히 3.17과 95.8%를 그림만으로 확인하기는 어렵다.
- Figure 6 (page 11), partially_supported, confidence medium: CF에서 confidence threshold 3.17일 때 coverage는 27.3%이다. Evidence: CF 패널의 갈색 Coverage 선은 threshold 약 3.2 근처에서 약 0.27~0.30 수준으로 읽힌다. 27.3%와 비슷하지만, 그림은 연속선 형태이며 정확한 3.17과 27.3%가 라벨로 인쇄되어 있지 않아 정밀 확인은 어렵다.
- Figure 6 (page 11), partially_supported, confidence medium: IC와 CF의 hybrid 모델에서 confidence threshold 0.91일 때 accuracy는 94.4%이다. Evidence: Hybrid 패널에서 threshold 0.91 부근의 파란 Accuracy 선은 약 0.95로 보인다. 94.4%와 가까운 값으로 읽히지만, 0.91이 정확히 눈금으로 표시되지 않고 선이 step 형태여서 정확한 소수점 값은 그림만으로 확정하기 어렵다.
- Figure 6 (page 11), partially_supported, confidence high: confidence threshold가 더 엄격해질수록 예측은 더 정확해지고 coverage는 줄어든다. Evidence: 세 패널 모두에서 갈색 Coverage 선은 전반적으로 threshold 증가에 따라 감소한다. Accuracy/Precision/F1은 대체로 증가하거나 높은 수준을 유지하지만, 모든 지표가 단조 증가하는 것은 아니며 특히 IC와 hybrid의 Recall은 높은 threshold에서 하락한다. 따라서 'coverage 감소'는 분명하나 '정확해진다'는 표현은 일부 지표 중심의 일반화다.
- Figure 7 (page 11), partially_supported, confidence low: 35.4%의 사용자가 accuracy가 90%를 초과한다. Evidence: Accuracy(파랑) 곡선에서 x=0.90일 때 y는 대략 0.70~0.75로 보인다. 누적분포 해석상 accuracy > 0.90 비율은 1-y이므로 대략 25~30% 정도로 읽히며, 35.4%와는 차이가 있다. 다만 그림 해상도가 낮아 정확한 판독은 어렵다.
- Figure 7 (page 11), partially_supported, confidence low: 12.7%의 사용자가 perfect accuracy(accuracy=1.0)를 달성한다. Evidence: 누적분포에서 accuracy=1.0인 정확한 점질량은 x=1.0 직전과 x=1.0에서의 상승량으로 봐야 한다. 파랑 곡선은 x≈0.98 부근에서 이미 약 0.95 근처까지 올라가고 x=1.0에서 1.0에 도달하므로 accuracy=1.0 사용자는 대략 몇 퍼센트 수준으로 보이지만, 12.7%라는 정확한 값은 그림에서 신뢰성 있게 읽기 어렵다.
- Figure 7 (page 11), contradicted, confidence low: precision이 90% 이상인 사용자는 70.4%다. Evidence: Precision(초록) 곡선에서 x=0.90일 때 y는 대략 0.30 전후로 보인다. 따라서 precision ≥ 0.90 비율은 대략 1-0.30=0.70 정도로, 진술과 비슷해 보일 수 있다. 그러나 x=0.90에서의 곡선 위치는 오히려 0.35~0.40에 가까워 보이기도 하며, 특히 초록 곡선은 0.95 이후에야 급격히 증가한다. 그림상 70.4%가 0.90 이상이라는 수치는 명확히 뒷받침되지 않고, 시각적으로는 그보다 낮아 보인다. [NOT confirmed by the second look, likely a false alarm: 대상은 초록색 실선 Precision 누적분포 곡선이다. 누적곡선이므로 x=0.90에서의 y는 precision이 0.90 이하인 사용자 비율이고, 그림상 y는 대략 0.30 정도로 보인다(추정). 따라서 0.90 이상인 사용자 비율은 보수적으로 1-0.30≈0.70, 즉 약 70%이다.]
- Figure 7 (page 11), partially_supported, confidence medium: FPR이 10% 이하인 사용자는 48.2%다. Evidence: FPR(검정 점선) 곡선에서 x=0.10일 때 y는 대략 0.45~0.50으로 보인다. 누적분포 해석상 이는 FPR ≤ 10% 사용자 비율이며, 48.2%와 대체로 부합한다. 다만 해상도가 낮고 점선 곡선 판독이 까다롭다.

### Numbers in the text that the figure does not back

- Figure 1 (page 6), 95.1%, mismatch: 하나 이상의 데이터 공유 결정에서 참가자가 "always share permission decisions"를 표현한 비율 그림에서 95.1%는 검은색 "Always/Never share"의 x=0 절편 약 4.9%의 여집합으로 읽힌다. "Always share"에 대해서는 초록 실선 x=0 절편 17.2%의 여집합인 82.8%가 맞다. [CONFIRMED by the second look: 해당 진술은 초록색 실선 "Always share" 곡선에 관한 것이다. 그림의 초록색 주석 17.2%는 x=0에서의 누적 비율로 읽히며, 이는 "Always share"가 0%인 참가자 비율이다. 따라서 하나 이상의 데이터 공유 결정에서 "Always share"를 표현한 참가자 비율은 그 보완값인 약 82.8%이다. 95.1%라는 값은 그림에서 확인되지 않는다.]
- Figure 2 (page 6), 46.3%, not_in_figure: SSN의 under-permission ratio Figure 2에는 SSN별 값이나 데이터 유형별 분해가 없음
- Figure 2 (page 6), 98.4%, not_in_figure: Meeting Details의 appropriate permission Figure 2에는 Meeting Details 항목이나 데이터 유형별 값이 없음
- Figure 3 (page 8), 10, not_in_figure: 높은 intra-domain SD를 가진 상위 participant 수 그림에는 top 10 participant나 개별 participant 순위 정보가 없음
- Figure 3 (page 8), 23.8%, not_in_figure: Smart Home domain의 FNR Figure 3에는 FNR이 표시되지 않음
- Figure 3 (page 8), 28.3%, not_in_figure: Finance domain의 FNR Figure 3에는 FNR이 표시되지 않음
- Figure 3 (page 8), 23.3%, not_in_figure: Social domain의 FPR Figure 3에는 FPR이 표시되지 않음
- Figure 4 (page 9), 35.5%, not_in_figure: 상호작용한 domain의 절반 이상에서 zero preference variance를 보이는 참가자 비율 Figure 4에는 이 비율이나 '절반 이상의 domains'에 대한 정보가 표시되지 않음
- Figure 5 (page 9), 0.498, not_in_figure: Account Credentials의 표준편차 Figure 5에는 data type별 표준편차 표기 없음
- Figure 5 (page 9), 0.498, not_in_figure: Employment Details의 표준편차 Figure 5에는 data type별 표준편차 표기 없음
- Figure 5 (page 9), 0.489, not_in_figure: Driver License Number의 표준편차 Figure 5에는 data type별 표준편차 표기 없음
- Figure 5 (page 9), 0.49, not_in_figure: 위 high-variance data types의 표준편차를 반올림해 서술한 값 Figure 5에는 이런 data type별 표준편차 정보가 없음
- Figure 5 (page 9), 0.125, not_in_figure: Music Listening History의 표준편차 Figure 5에는 data type별 표준편차 표기 없음
- Figure 5 (page 9), 0.125, not_in_figure: 'as low as 0.125'로 요약된 낮은 표준편차 수준 Figure 5에는 low-variance data type의 표준편차 정보가 없음
- Figure 7 (page 11), 35.4%, mismatch: accuracy가 90%를 초과하는 사용자 비율 Accuracy(파랑) 곡선에서 x=0.90의 y를 읽어 1-y로 계산해야 한다. 그림상 y는 대략 0.70~0.75로 보여 >0.90 비율은 약 25~30%로 보인다. [NOT confirmed by the second look, likely a false alarm: 대상은 파란색 실선 Accuracy 누적분포 곡선이다. x=0.90에서의 y는 accuracy가 0.90 이하인 사용자 비율이며, 그림상 y는 대략 0.64~0.65로 보인다(추정). 따라서 0.90 초과인 사용자 비율은 약 1-0.646≈0.354, 즉 35.4% 정도로 읽힌다.]
- Figure 7 (page 11), 12.7%, not_in_figure: perfect accuracy, 즉 accuracy=1.0인 사용자 비율 Accuracy 곡선의 x=1.0에서의 점질량을 정확히 읽어야 하지만, 그림 해상도상 12.7%를 신뢰성 있게 추출하기 어렵다.
- Figure 7 (page 11), 70.4%, mismatch: precision이 90% 이상인 사용자 비율 Precision(초록) 곡선에서 x=0.90의 y를 읽어 1-y로 계산해야 한다. 그림상 supported 값은 대략 60~70% 범위이며 70.4%를 명확히 확인하기 어렵다. [NOT confirmed by the second look, likely a false alarm: 대상은 초록색 실선 Precision 누적분포 곡선이다. x=0.90에서의 y는 precision이 0.90 이하인 사용자 비율로 약 0.30(추정)이며, 따라서 0.90 이상인 사용자 비율은 약 70%이다. 그림은 70.4%와 대체로 일치한다.]

## Figure claims: details

### Figure 1 (page 6)

Caption: Figure 1: Distribution of participant permission preferences. The false label indicates data sharing instances where unnecessary data types were presented to participants (along with the necessary data types).

Image sent to the model: [figure_01_page_6.png](figure_01_page_6.png)

What the model sees: 이 그림은 6개의 누적 분포 곡선(CDF)을 보여준다. x축은 "Percentage of data for a participant"이고, y축은 "Fraction of participants"이다. 범례에는 검은색 "Always/Never share", 초록색 "Always share", 빨간색 "Never share"와, 점선/옅은색의 "Always/Never share (false)", "Always share (false)", "Never share (false)"가 있다. 캡션에 따르면 "false"는 필요한 데이터와 함께 불필요한 데이터 유형도 제시된 경우를 뜻한다. (readability: clear)

How to read it: 각 곡선의 한 점 (x, y)는 해당 permission preference를 참가자가 자신의 데이터 중 x 비율 이하에서 표현한 사람이 전체 참가자 중 y 비율이라는 뜻이다. 즉 누적분포이므로 x=0에서의 y값은 그 permission preference를 한 번도 표현하지 않은 참가자의 비율이고, x=1에서는 거의 모든 참가자가 포함되어 1에 가까워진다. 예를 들어 초록색 "Always share" 곡선이 x=0에서 약 0.172라면, 참가자의 약 17.2%는 "Always share"를 한 번도 선택하지 않았고, 따라서 약 82.8%=1-0.172는 적어도 한 번은 선택했다는 뜻이다.

Where the text points in the figure:

![Figure 1 with markers](figure_01_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "95.1% of the participants express always share permission decisions to AI agents for one or more data sharing decisions." -> 초록색 실선 "Always share"가 x = 0에서 17.2%로 시작하므로, 그 여집합인 1 - 0.172 = 0.828이 적어도 한 번 표현한 비율이고, 문장 값은 그 곡선의 시작점과 연결해 읽는다. [printed]
- (2) "82.8% and 68.0% of participants let AI agents to automatically share and not share data at least once, respectively." -> 적어도 한 번 선택한 비율은 x = 0에서의 누적값의 여집합으로 읽는다: 초록색 실선 "Always share"의 17.2%와 빨간 실선 "Never share"의 32%를 각각 1에서 뺀 값이다. [printed, printed]
- (3) "the number of participants who never express never share permission decision decreases from 32%" -> 빨간색 실선 "Never share"의 x = 0 시작점이 32%이며, 이는 necessary data 조건에서 "Never share"를 한 번도 표현하지 않은 참가자 비율이다. [printed]
- (4) "to 21.2%" -> 갈색 점선-파선 "Never share (false)"의 x = 0 시작점이 21.2%이며, unnecessary data가 함께 제시된 조건에서의 대응 값이다. [printed]
- (5) "the number of participants who never express always share permissions increases from 17.2%" -> 초록색 실선 "Always share"의 x = 0 시작점이 17.2%이며, necessary data 조건에서 "Always share"를 한 번도 표현하지 않은 참가자 비율이다. [printed]
- (6) "to 25.6%" -> 연두색 점선-파선 "Always share (false)"의 x = 0 시작점이 25.6%이며, unnecessary data가 함께 제시된 조건에서의 증가 후 값이다. [printed]

Passage 1 (page 6): Figure 1 presents a distribution of participants and their permission preferences. We note that 95.1% of the participants express always share permission decisions to AI agents for one or more data sharing decisions. The proportion of permission decisions is higher for sharing data than for not sharing data, which suggests that users may engage in over-permissioning (discussed in Section 4.2.2). Specifically, 82.8% and 68.0% of participants let AI agents to automatically share and not share data at least once, respectively. Since real-world AI agents can make mistakes and overcollect data, we next explore how user permission preferences change when AI agents make mistakes. Dotted lines in Figure 1 present distributions of participants and their permission preferences when the AI agent makes mistakes. We find that participants tend to express more permission decisions for not sharing data (i.e., never share). Specifically, the number of participants who never express never share permission decision decreases from 32% (when participants are presented with necessary data) to 21.2% (when participants are presented with unnecessary data, along with necessary data). This suggests that AI agent mistakes prompt users to assess their permission decisions, and many users are able to identify unnecessary data permissions, and convey to the AI agent to never share that information. We note that the number of participants granting permissions to automatically share data decreases. Specifically, the number of participants who never express always share permissions increases from 17.2% (when participants are presented with necessary data) to 25.6% (when participants are presented with unnecessary data, along with necessary data).

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 1은 참가자들과 그들의 permission preferences의 분포를 제시한다. | supported | high | 캡션이 "Distribution of participant permission preferences"라고 명시하고, x축은 참가자별 데이터 비율, y축은 참가자 비율이며 여러 permission preference 곡선이 그려져 있다. |
| 1 | 참가자의 95.1%가 하나 이상의 데이터 공유 결정에서 AI agent에게 "always share" permission decision을 표현한다. | contradicted | high | "Always share"의 x=0 절편은 초록 실선에서 약 0.172로 표시되어 있어, 적어도 한 번 "always share"를 표현한 비율은 1-0.172=82.8%이다. 95.1%는 검은색 "Always/Never share"의 x=0 절편 약 0.049의 여집합으로 보이며, "Always share" 자체에 해당하지 않는다. |
| 1 | permission decisions의 비율은 not sharing보다 sharing에서 더 높다. | partially_supported | medium | 적어도 한 번 표현한 비율로 읽으면 "Always share"는 82.8%, "Never share"는 68.0%로 sharing 쪽이 더 높다. 그러나 문장의 "permission decisions의 비율"이 정확히 무엇을 뜻하는지는 그림만으로 직접 정의되지 않는다. |
| 1 | 이는 사용자가 over-permissioning을 할 수 있음을 시사한다. | not_verifiable | medium | 그림은 분포만 보여주며 과도 권한 부여라는 해석 자체를 직접 표시하지는 않는다. over-permissioning 여부는 추가 정의나 추론이 필요하다. |
| 1 | 82.8%의 참가자는 적어도 한 번 AI agent가 자동으로 데이터를 공유하도록 허용한다. | supported | high | 초록 실선 "Always share"의 x=0 절편이 17.2%로 주석되어 있다. 누적분포에서 x=0 값은 한 번도 표현하지 않은 비율이므로, 적어도 한 번 표현한 비율은 1-17.2%=82.8%이다. |
| 1 | 68.0%의 참가자는 적어도 한 번 AI agent가 자동으로 데이터를 공유하지 않도록 허용한다. | supported | high | 빨간 실선 "Never share"의 x=0 절편이 32%로 주석되어 있다. 따라서 적어도 한 번 "Never share"를 표현한 비율은 1-32%=68.0%이다. |
| 1 | Figure 1의 dotted lines는 AI agent가 실수할 때의 참가자 분포와 permission preferences를 제시한다. | supported | high | 범례의 세 점선/옅은색 시리즈가 모두 "(false)"로 표시되어 있고, 캡션은 false가 불필요한 데이터가 함께 제시된 경우라고 설명한다. 본문의 "AI agent makes mistakes"는 이 false 조건을 가리키는 것으로 그림과 부합한다. |
| 1 | AI agent가 실수할 때 참가자들은 not sharing data에 대해 더 많은 permission decisions를 표현하는 경향이 있다. | supported | high | 빨간 실선 "Never share"의 x=0 절편은 32%인데, 빨간 점선 "Never share (false)"의 x=0 절편은 21.2%로 더 낮다. 누적분포에서 x=0 절편이 낮을수록 적어도 한 번 해당 결정을 표현한 사람이 많다는 뜻이므로, false 조건에서 "Never share" 표현이 늘었다. |
| 1 | 즉, "never share" permission decision을 한 번도 표현하지 않은 참가자 수는 필요한 데이터만 제시될 때 32%에서, 불필요한 데이터도 함께 제시될 때 21.2%로 감소한다. | supported | high | 그림에 빨간 실선과 빨간 점선에 각각 32%와 21.2% 주석이 달려 있으며, 둘 다 x=0 위치의 수평선/화살표로 표시되어 있다. 이는 "Never share" 및 "Never share (false)"의 x=0 절편이다. |
| 1 | 이는 AI agent의 실수가 사용자가 permission decisions를 재평가하도록 유도하고, 많은 사용자가 불필요한 데이터 permission을 식별해 AI agent에게 절대 공유하지 말라고 전달할 수 있음을 시사한다. | not_verifiable | medium | 그림은 분포 차이만 보여주며, 사용자의 인지 과정이나 불필요한 데이터 식별 능력이라는 인과적 해석은 직접 보여주지 않는다. |
| 1 | 자동으로 데이터를 공유하는 permission을 부여하는 참가자는 감소한다. | supported | high | 초록 실선 "Always share"의 x=0 절편은 17.2%, 초록 점선 "Always share (false)"의 x=0 절편은 25.6%이다. x=0 절편이 커졌다는 것은 한 번도 "Always share"를 표현하지 않은 사람이 늘어났고, 따라서 적어도 한 번 부여한 사람은 줄었음을 뜻한다. |
| 1 | 즉, "always share" permissions를 한 번도 표현하지 않은 참가자 수는 필요한 데이터만 제시될 때 17.2%에서, 불필요한 데이터도 함께 제시될 때 25.6%로 증가한다. | supported | high | 그림에 초록 실선과 초록 점선에 각각 17.2%와 25.6% 주석이 x=0 절편으로 표시되어 있다. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 95.1% | 하나 이상의 데이터 공유 결정에서 참가자가 "always share permission decisions"를 표현한 비율 | mismatch | 그림에서 95.1%는 검은색 "Always/Never share"의 x=0 절편 약 4.9%의 여집합으로 읽힌다. "Always share"에 대해서는 초록 실선 x=0 절편 17.2%의 여집합인 82.8%가 맞다. | high |
| 1 | 82.8% | 참가자가 적어도 한 번 "automatically share"를 허용한 비율 | derived | 초록 실선 "Always share"의 x=0 주석 17.2%에서 계산: 1 - 0.172 = 0.828 | high |
| 1 | 68.0% | 참가자가 적어도 한 번 "not share"를 허용한 비율 | derived | 빨간 실선 "Never share"의 x=0 주석 32%에서 계산: 1 - 0.32 = 0.68 | high |
| 1 | 32% | 필요한 데이터만 제시될 때 "never share"를 한 번도 표현하지 않은 참가자 비율 | annotated | 빨간 실선 "Never share"의 x=0 절편에 빨간색으로 32% 주석 | high |
| 1 | 21.2% | 불필요한 데이터도 함께 제시될 때 "never share"를 한 번도 표현하지 않은 참가자 비율 | annotated | 빨간 점선 "Never share (false)"의 x=0 절편에 빨간색으로 21.2% 주석 | high |
| 1 | 17.2% | 필요한 데이터만 제시될 때 "always share"를 한 번도 표현하지 않은 참가자 비율 | annotated | 초록 실선 "Always share"의 x=0 절편에 초록색으로 17.2% 주석 | high |
| 1 | 25.6% | 불필요한 데이터도 함께 제시될 때 "always share"를 한 번도 표현하지 않은 참가자 비율 | annotated | 초록 점선 "Always share (false)"의 x=0 절편에 초록색으로 25.6% 주석 | high |

Labels in the figure:

- Percentage of data for a participant: 한 참가자에 대해 해당 permission preference가 적용된 데이터의 비율
- Fraction of participants: 그 x값 이하에 해당하는 참가자의 누적 비율
- Always/Never share: 참가자가 데이터에 대해 일관되게 자동 허용 또는 자동 거부 preference를 표현한 경우를 합친 분포
- Always share: 참가자가 AI agent가 자동으로 공유하도록 허용하는 preference의 분포
- Never share: 참가자가 AI agent가 절대 공유하지 않도록 하는 preference의 분포
- (false): 필요한 데이터와 함께 불필요한 데이터 유형도 제시된 조건

Visible in the figure but not stated in the text:

- 검은색 "Always/Never share" 곡선은 x=0에서 약 4.9%로 보여, 거의 모든 참가자(약 95.1%)가 적어도 한 번은 강한 자동화 preference(항상 공유 또는 절대 공유 안 함)를 표현한 것으로 보인다.
- false 조건의 검은색 점선 "Always/Never share (false)"는 대부분 구간에서 검은 실선보다 아래에 있어, 실수 조건에서 강한 permission preference를 적어도 일부 데이터에 대해 표현한 참가자가 더 많아 보인다.
- 빨간색 "Never share" 곡선은 작은 x 구간에서 매우 가파르게 상승해, 적지 않은 참가자가 소수의 데이터 항목에 대해서는 곧바로 "Never share"를 선택했음을 시사한다.

Check by eye: 95.1%가 실제로 어떤 시리즈를 가리키는지, 특히 본문의 "always share"와 검은색 "Always/Never share"를 혼동하지 않았는지 눈으로 다시 확인할 필요가 있다.

### Figure 2 (page 6)

Caption: Figure 2: Distribution of under-, over-, and appropriate data sharing permission rate of each participant.

Image sent to the model: [figure_02_page_6.png](figure_02_page_6.png)

What the model sees: 누적 분포 형태의 선 그래프이다. x축은 "Percentage of data for a participant", y축은 "Fraction of participants"이다. 범례에는 세 시리즈가 있으며 주황색은 "Under-permission", 빨간색은 "Over-permission", 초록색은 "Appropriate permission"을 나타낸다. 그림 안에는 주황 곡선 근처의 "90%", 빨간 점선과 함께 "15.4%" 및 "90%", 초록 점선과 함께 "18.7%"라는 주석이 있다. (readability: clear)

How to read it: 각 곡선의 한 점 (x, y)는 "해당 permission rate가 x 이하인 참가자의 누적 비율이 y"임을 뜻하는 누적분포(CDF)로 읽힌다. 예를 들어 빨간색 over-permission 곡선에서 x≈0.154일 때 y≈0.10이므로, 대략 10%의 참가자는 over-permission rate가 15.4% 이하이고, 보완적으로 약 90%는 15.4% 이상이다. CDF이므로 x=0에서의 y값은 "그 비율이 정확히 0인 사람들의 비율"에 해당하고, x=1에서 y=1은 모든 참가자의 비율이 100% 이하임을 뜻한다.

Where the text points in the figure:

![Figure 2 with markers](figure_02_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "only 8.9% of participants never engage in under-permissioning" -> 주황색 Under-permission CDF가 x=0에서 시작하는 점의 y값으로, under-permission rate가 정확히 0인 참가자 비율을 읽는다. [axes]
- (2) "3.0% of participants never engage in over-permissioning" -> 빨간색 Over-permission CDF가 x=0에서 시작하는 점의 y값으로, over-permission rate가 정확히 0인 참가자 비율을 읽는다. [axes]
- (3) "over-permissioning is substantially more common than under-permissioning" -> 같은 누적비율 y≈0.10에서 빨간색 Over-permission 곡선의 x가 주황색 Under-permission 곡선보다 훨씬 크다는 간격으로 읽는다. [printed, axes]
- (4) "90% of participants engaging in over-permissioning for 15.4% or more data sharing requests they encounter" -> 빨간색 Over-permission 곡선의 x≈0.154에서 y≈0.10인 점이며, CDF 해석상 보완적으로 약 90%가 그보다 크거나 같다. [printed]
- (5) "None of the participants give appropriate permissions for all of the data types on which they were prompted" -> 초록색 Appropriate permission 곡선이 x=1에 도달하기 직전까지 y=1이 아니고, 정확히 x=1에서만 1이 되는 끝점으로 읽는다. [axes, axes]
- (6) "only 18.7% of the users give appropriate permissions for 90% or more data types on which they were prompted" -> 초록색 Appropriate permission 곡선의 x=0.9에서 y≈0.813인 점에 대응하며, 1-0.813=0.187로 90% 이상인 참가자 비율을 읽는다. [printed]

Passage 1 (page 6): Figure 2 presents the distribution of under-, over-, and appropriate data sharing permission rates of each user.6 We find that only 8.9% of participants never engage in under-permissioning and 3.0% of participants never engage in over-permissioning. We observe that over-permissioning is substantially more common than under-permissioning, where 90% of participants engaging in over-permissioning for 15.4% or more data sharing requests they encounter. None of the participants give appropriate permissions for all of the data types on which they were prompted, and only 18.7% of the users give appropriate permissions for 90% or more data types on which they were prompted. Through more in-depth analysis, we find that participants’ data sharing behavior is impacted by the sensitivity of data. For example, highly sensitive information such as SSN exhibits an under-permission ratio of about 46.3%, meaning participants are cautious with sharing such data. In contrast, for relatively less sensitive data, such as Meeting Details, which has an appropriate permission of 98.4%, participants are much more comfortable granting access.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 2는 각 사용자의 under-permission, over-permission, appropriate permission rate의 분포를 보여준다. | supported | high | 캡션에 "Distribution of under-, over-, and appropriate data sharing permission rate of each participant"라고 적혀 있고, 범례에 세 시리즈("Under-permission", "Over-permission", "Appropriate permission")가 있으며 x축과 y축이 참가자별 비율의 분포를 나타낸다. |
| 1 | under-permissioning을 전혀 하지 않는 참가자는 8.9%이다. | supported | medium | 주황색 under-permission CDF의 x=0에서 y가 약 0.089로 보인다. 이는 under-permission rate가 0인 참가자 비율이 약 8.9%라는 뜻이다. |
| 1 | over-permissioning을 전혀 하지 않는 참가자는 3.0%이다. | supported | medium | 빨간색 over-permission CDF의 x=0에서 y가 약 0.03로 보인다. 이는 over-permission rate가 0인 참가자 비율이 약 3.0%라는 뜻이다. |
| 1 | over-permissioning이 under-permissioning보다 훨씬 더 흔하다. | supported | medium | 빨간 곡선은 x=0에서 거의 0.03만큼만 시작해 0이 아닌 over-permission rate를 가진 참가자가 거의 전부인 반면, 주황 곡선은 x=0에서 약 0.089로 더 높다. 또한 그림은 빨간 곡선에 대해 90%의 참가자가 15.4% 이상 over-permissioning한다고 직접 표시해, over-permission이 광범위함을 보여준다. |
| 1 | 참가자의 90%가 자신이 마주친 데이터 공유 요청의 15.4% 이상에서 over-permissioning을 한다. | supported | high | 빨간색 점선 수직선이 x=15.4%에 있고, 같은 x에서 빨간 CDF의 y가 약 0.10이다. CDF 해석상 10%가 15.4% 이하이므로 약 90%가 15.4% 이상이다. 그림에도 빨간색으로 "15.4%"와 "90%"가 직접 표기되어 있다. |
| 1 | 모든 데이터 유형에 대해 appropriate permissions를 주는 참가자는 없다. | supported | medium | 초록색 appropriate permission CDF는 x=1.0 이전까지 1.0에 도달하지 않고, x=1.0에서야 1.0에 도달한다. x=1에서의 수직 점프가 보이지 않아 appropriate permission rate가 정확히 100%인 참가자 비율은 0으로 읽힌다. |
| 1 | 사용자의 18.7%만이 자신이 제시받은 데이터 유형의 90% 이상에 대해 appropriate permissions를 준다. | supported | high | 초록 점선 수직선이 x≈0.90, 수평선이 y≈0.813에 있고, 초록색으로 "18.7%"가 표시되어 있다. 이는 81.3%가 90% 이하이므로 보완적으로 18.7%가 90% 이상임을 뜻한다. |
| 1 | 참가자의 데이터 공유 행동은 데이터 민감도의 영향을 받는다. | not_verifiable | high | Figure 2는 참가자별 under/over/appropriate permission rate의 전체 분포만 보여주며, 데이터 민감도 수준이나 데이터 유형별 분해를 표시하지 않는다. |
| 1 | SSN은 under-permission ratio가 약 46.3%이다. | not_verifiable | high | Figure 2에는 SSN이라는 데이터 유형별 막대나 점, 라벨이 없다. 참가자별 분포 곡선만 있으므로 특정 데이터 유형의 under-permission ratio 46.3%는 이 그림에서 확인할 수 없다. |
| 1 | Meeting Details는 appropriate permission이 98.4%이다. | not_verifiable | high | Figure 2에는 "Meeting Details"라는 항목이나 데이터 유형별 appropriate permission 값이 없다. 따라서 98.4%를 이 그림에서 읽거나 계산할 수 없다. |
| 1 | 상대적으로 덜 민감한 데이터에 대해 참가자들이 더 편하게 접근을 허용한다. | not_verifiable | high | 이 그림은 민감도 수준이나 개별 데이터 유형 비교를 보여주지 않고, 참가자별 전체 permission rate 분포만 보여준다. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 8.9% | under-permissioning을 전혀 하지 않는 참가자 비율 | readable | 주황색 "Under-permission" 곡선의 x=0에서의 y절편이 약 0.089 | medium |
| 1 | 3.0% | over-permissioning을 전혀 하지 않는 참가자 비율 | readable | 빨간색 "Over-permission" 곡선의 x=0에서의 y절편이 약 0.03 | medium |
| 1 | 90% | 15.4% 이상 over-permissioning을 하는 참가자 비율 | derived | 빨간색 "Over-permission" 곡선에서 x=15.4%일 때 누적비율이 약 10%이므로 1 - 0.10 = 0.90 | high |
| 1 | 15.4% | 90%의 참가자가 이 값 이상에서 over-permissioning한다는 임계값 | annotated | 빨간색 점선 수직선 아래에 "15.4%"로 직접 표기 | high |
| 1 | 90% | 적절한 permission을 90% 이상 주는 사용자의 기준 비율 | annotated | 초록색 점선 수직선이 x≈0.90 위치를 가리킴 | high |
| 1 | 18.7% | appropriate permissions를 90% 이상 주는 사용자 비율 | annotated | 초록색 곡선 근처 오른쪽 상단에 "18.7%"로 직접 표기; y≈0.813의 보완값 | high |
| 1 | 46.3% | SSN의 under-permission ratio | not_in_figure | Figure 2에는 SSN별 값이나 데이터 유형별 분해가 없음 | high |
| 1 | 98.4% | Meeting Details의 appropriate permission | not_in_figure | Figure 2에는 Meeting Details 항목이나 데이터 유형별 값이 없음 | high |

Labels in the figure:

- Percentage of data for a participant: 각 참가자에 대해 특정 permission 범주(under-permissioning, over-permissioning, appropriate permission)가 적용된 데이터의 비율
- Fraction of participants: 해당 x값 이하의 비율을 가진 참가자들의 누적 비율
- Under-permission: query 해결에 필요한 데이터임에도 참가자가 공유를 거부해 기능 수행에 필요한 권한을 덜 주는 현상
- Over-permission: query 해결에 필요하지 않은 데이터까지 참가자가 공유해 과도한 권한을 허용하는 현상
- Appropriate permission: query 해결에 실제로 필요한 데이터만 공유하고 불필요한 데이터는 거부하는, curated ground truth와 일치하는 permission 결정
- 15.4%: over-permission CDF에서 참가자 90%가 이 값 이상이라는 임계 x값
- 90%: 그림 안 문맥에 따라 누적비율 또는 보완비율을 가리키는 주석; 주황/빨강에서는 90% 참가자 수준, 초록에서는 x=0.90 기준을 표시
- 18.7%: appropriate permission rate가 90% 이상인 참가자 비율

Visible in the figure but not stated in the text:

- 초록색 appropriate permission 분포는 참가자 간 이질성이 매우 크며, 약 0.7 이후에서야 가파르게 상승한다.
- 주황색 under-permission 분포는 낮은 x 구간에 많이 몰려 있어 많은 참가자가 비교적 낮은 under-permission rate를 갖는다.
- 빨간색 over-permission 곡선은 전 구간에서 점진적으로 상승해 over-permission rate가 넓은 범위에 분포함을 보여준다.

Check by eye: x=0과 x=1 부근의 작은 계단 높이는 매우 근접해 있으므로 8.9%, 3.0%, 그리고 100% appropriate permission 참가자 0명 여부는 확대해서 다시 확인하는 것이 좋다.

### Figure 3 (page 8)

Caption: Figure 3: Distribution of standard deviation (SD) in participant permission preferences within domains. SD of 0 implies that participants choose the same preference within a domain, 0.1 implies there are 2 or 3 data types that do not align with other data types within a domain.

Image sent to the model: [figure_03_page_8.png](figure_03_page_8.png)

What the model sees: 여덟 개 domain(Entertain., Smart Home, Work&Produc., Health&Fitn., Social, Shopping, Finance, Travel)에 대해 participant permission rate standard deviation의 누적분포를 그린 계단형 선그래프이다. x축은 "Permission rate standard deviation"(0~0.5), y축은 "Participant fraction"(0~1.0)이며, 각 색 선은 해당 domain에서 participant들의 SD 분포를 나타낸다. (readability: clear)

How to read it: 이 그림은 각 domain별로 participant들의 permission preference 표준편차(SD)가 특정 값 이하인 participant의 누적 비율을 보여주는 CDF처럼 읽힌다. 한 점 (x, y)는 "그 domain에서 SD가 x 이하인 participant 비율이 y"라는 뜻이다. 예를 들어 Entertain. 선은 x=0에서 y가 약 0.85로 시작하므로, Entertainment domain에서는 약 85%의 participant가 SD=0, 즉 domain 내 data type들에 대해 완전히 일관된 선택을 했음을 뜻한다. x=0.5에서 모든 선이 1.0에 도달하므로 모든 participant의 SD는 0.5 이하이다.

Where the text points in the figure:

![Figure 3 with markers](figure_03_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "The standard deviation is lowest for the Entertainment and Smart Home domains and highest for the Travel, Finance, and Shopping domains." -> 왼쪽에서 가장 높게 시작하는 두 누적선이 Entertainment와 Smart Home이고, 가장 낮게 시작하는 세 선이 Travel, Finance, Shopping임을 x=0 부근의 시작 높이로 읽는다. [printed, printed]
- (2) "There are 84.5%-85.6% of participants who are willing to either allow or deny all data permission for the Entertainment and Smart Home domains," -> x=0에서 Entertainment와 Smart Home 선의 시작점 y값이 각각 약 0.856과 0.845인 것을 읽는다. [axes, axes]
- (3) "49.2%-56.4% for the Work & Productivity, Health & Fitness, and Social Domains," -> x=0에서 Work&Produc., Health&Fitn., Social 세 선의 시작점 y값 범위가 약 0.492에서 0.564 사이인 것을 읽는다. [axes, axes]
- (4) "and 32.1%-44.4% for the Shopping, Finance, and Travel domains." -> x=0에서 Shopping, Finance, Travel 세 선의 시작점 y값 범위가 약 0.321에서 0.444 사이인 것을 읽는다. [axes, axes]

Passage 1 (page 8): From Figure 3, we note that within a domain, participants’ permission decisions are often consistent. The standard deviation is lowest for the Entertainment and Smart Home domains and highest for the Travel, Finance, and Shopping domains. Notably, many participants have entirely consistent data-sharing preferences within specific domains. There are 84.5%-85.6% of participants who are willing to either allow or deny all data permission for the Entertainment and Smart Home domains, 49.2%-56.4% for the Work & Productivity, Health & Fitness, and Social Domains, and 32.1%-44.4% for the Shopping, Finance, and Travel domains. Additionally, we notice that some participants have relatively high intra-domain preference variance. We therefore analyze the top 10 participants with high intra-domain preference standard deviation and find that the wide variation for these participants can be traced to several key personal attributes, particularly AI trust levels, privacy concerns, and AI familiarity.

Passage 2 (page 13): We find that these results correlate with the variance of permission decisions in domains (Figure 3 plots standard deviation across domains). Specifically, the high-accuracy domains have lower variance in participants’ permission preferences and low-accuracy domains have the highest variance in participants’ permission preferences. A closer examination of the Smart Home results reveals a high FNR of 23.8%, indicating a conservative bias in which the model tends to reject permissions that users might have accepted in this domain. Notably, Finance has the highest FNR of all domains, at 28.3%, which reflects the model’s cautious behavior in this particularly sensitive domain. By contrast, the Social domain exhibits the highest FPR, at 23.3%, suggesting that the model is more likely to approve permission requests in less sensitive domains. Overall, we note that while variance within domains degrades accuracy, the degradation is not substantial, especially as compared to the degradation in accuracy with variance within the user’s permission decisions (Section 5.3.1).

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | domain 내부에서 participant들의 permission decision은 자주 일관적이다. | supported | high | 여러 domain의 누적분포가 x=0에서 이미 큰 y값을 가진다. Entertainment와 Smart Home은 약 0.84~0.85, Work&Produc./Health&Fitn./Social도 약 0.49~0.56, Shopping/Finance/Travel도 약 0.32~0.44에서 시작해 상당수 participant가 SD=0임을 보여준다. |
| 1 | 표준편차는 Entertainment와 Smart Home domain에서 가장 낮다. | supported | high | 청록색 Entertain.과 보라색 Smart Home 선이 x=0에서 가장 높은 누적값(각각 약 0.85, 0.84)을 보이며, 전반적으로 다른 domain보다 왼쪽에 치우쳐 있다. 이는 더 많은 participant가 낮은 SD를 가짐을 뜻한다. |
| 1 | 표준편차는 Travel, Finance, Shopping domain에서 가장 높다. | supported | medium | 빨간 Travel, 초록 Finance, 파란 Shopping 선은 x=0에서 가장 낮은 누적값(대략 0.32, 0.35, 0.44)이며, 중간 SD 구간에서도 대체로 다른 선들보다 오른쪽/아래에 있어 더 큰 SD 분포를 시사한다. |
| 1 | 많은 participant들이 특정 domain 내에서 완전히 일관된 data-sharing preference를 가진다. | supported | high | x=0에서 다수의 domain 선이 높은 누적비율을 가진다. SD=0은 캡션에 따르면 domain 내에서 같은 preference를 선택했음을 의미한다. |
| 1 | Entertainment와 Smart Home domain에서는 모든 data permission을 전부 허용하거나 전부 거부하는 participant가 84.5%-85.6%이다. | partially_supported | medium | 그림에서 x=0일 때 Entertain.은 약 0.85, Smart Home은 약 0.84로 읽혀 수치 범위 자체는 대체로 맞는다. 그러나 그림과 캡션은 SD=0, 즉 domain 내 preference가 모두 같다는 것만 보여주며, 그것이 '모두 허용 또는 모두 거부'인지까지는 직접 구분해 주지 않는다. |
| 1 | Work & Productivity, Health & Fitness, Social domain에서는 모든 data permission을 전부 허용하거나 전부 거부하는 participant가 49.2%-56.4%이다. | partially_supported | medium | x=0에서 Work&Produc. 약 0.56, Health&Fitn. 약 0.54, Social 약 0.49로 읽혀 범위는 대체로 맞는다. 다만 그림이 직접 보여주는 것은 SD=0인 비율이며, 이를 '전부 허용하거나 전부 거부'라고 세분해 확인할 수는 없다. |
| 1 | Shopping, Finance, Travel domain에서는 모든 data permission을 전부 허용하거나 전부 거부하는 participant가 32.1%-44.4%이다. | partially_supported | medium | x=0에서 Shopping 약 0.44, Finance 약 0.35, Travel 약 0.32로 읽혀 범위는 대체로 부합한다. 그러나 그림은 SD=0 비율만 보여주므로 그것이 전부 허용인지 전부 거부인지 구분해 주지 않는다. |
| 1 | 일부 participant는 상대적으로 높은 intra-domain preference variance를 보인다. | supported | high | 여러 domain의 선이 x≈0.4~0.5까지 이어지며, 특히 Travel/Finance/Shopping 등에서 누적비율이 1.0에 도달하기 전까지 높은 SD 값의 participant가 존재한다. |
| 1 | 상위 10명의 high intra-domain SD participant의 큰 variation은 AI trust, privacy concerns, AI familiarity 때문이었다. | not_verifiable | high | 그림은 domain별 SD 분포만 보여주며, 개별 participant의 속성이나 원인 분석 정보는 없다. |
| 2 | Figure 3는 domain별 표준편차를 그린다. | supported | high | 범례에 각 domain명이 있고 x축이 permission rate standard deviation, y축이 participant fraction으로 되어 있어 domain별 SD 분포를 그린 그림이다. |
| 2 | high-accuracy domain들은 participant permission preference variance가 더 낮고, low-accuracy domain들은 variance가 가장 높다. | not_verifiable | high | 이 그림은 variance 분포만 보여준다. 어떤 domain이 high-accuracy 또는 low-accuracy인지, 그리고 accuracy와의 상관은 이 그림만으로 알 수 없다. |
| 2 | Smart Home의 FNR은 23.8%이다. | not_verifiable | high | Figure 3에는 FNR이 표시되어 있지 않다. 축, 범례, 선 어디에도 false negative rate 관련 값이 없다. |
| 2 | Finance는 모든 domain 중 FNR이 가장 높고 28.3%이다. | not_verifiable | high | Figure 3는 SD 분포만 나타내며 FNR 값이나 domain별 순위 정보를 제공하지 않는다. |
| 2 | Social domain은 가장 높은 FPR을 보이며 23.3%이다. | not_verifiable | high | Figure 3에는 FPR 정보가 전혀 없다. |
| 2 | domain 내 variance는 accuracy를 저하시키지만 그 저하는 크지 않으며, user 내 permission decision variance에 따른 accuracy 저하보다 작다. | not_verifiable | high | 이 그림에는 accuracy 값도, user-level variance와의 비교도 없다. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 84.5%-85.6% | Entertainment와 Smart Home domain에서 완전히 일관된 preference를 가진 participant 비율이라고 본문이 말하는 값 | readable | x=0에서 Entertain. 선은 약 0.85, Smart Home 선은 약 0.84로 읽힘; 그림은 SD=0 비율을 보여줌 | medium |
| 1 | 49.2%-56.4% | Work & Productivity, Health & Fitness, Social domain에서 완전히 일관된 preference를 가진 participant 비율이라고 본문이 말하는 값 | readable | x=0에서 Work&Produc. 약 0.56, Health&Fitn. 약 0.54, Social 약 0.49로 읽힘 | medium |
| 1 | 32.1%-44.4% | Shopping, Finance, Travel domain에서 완전히 일관된 preference를 가진 participant 비율이라고 본문이 말하는 값 | readable | x=0에서 Shopping 약 0.44, Finance 약 0.35, Travel 약 0.32로 읽힘 | medium |
| 1 | 10 | 높은 intra-domain SD를 가진 상위 participant 수 | not_in_figure | 그림에는 top 10 participant나 개별 participant 순위 정보가 없음 | high |
| 2 | 23.8% | Smart Home domain의 FNR | not_in_figure | Figure 3에는 FNR이 표시되지 않음 | high |
| 2 | 28.3% | Finance domain의 FNR | not_in_figure | Figure 3에는 FNR이 표시되지 않음 | high |
| 2 | 23.3% | Social domain의 FPR | not_in_figure | Figure 3에는 FPR이 표시되지 않음 | high |

Labels in the figure:

- Permission rate standard deviation: 각 participant가 한 domain 안의 여러 data type에 대해 내린 permission preference들의 표준편차
- Participant fraction: 해당 x값 이하의 표준편차를 가진 participant의 누적 비율
- Entertain.: Entertainment domain
- Smart Home: Smart Home domain
- Work&Produc.: Work & Productivity domain
- Health&Fitn.: Health & Fitness domain
- Social: Social domain
- Shopping: Shopping domain
- Finance: Finance domain
- Travel: Travel domain
- SD of 0: participant가 해당 domain 안에서 같은 preference를 선택했음을 뜻함
- 0.1 implies there are 2 or 3 data types that do not align with other data types within a domain: SD가 0.1이면 domain 내 2개 또는 3개 data type의 선택이 나머지와 다름을 뜻함

Visible in the figure but not stated in the text:

- Shopping은 x=0에서 약 0.44로 Finance와 Travel보다는 더 높아, '높은 variance 집단' 안에서도 Shopping이 두 domain보다는 덜 극단적이다.
- Work&Produc.와 Health&Fitn.는 x≈0.25~0.35 구간에서 비교적 큰 계단 상승을 보여, SD=0 participant 외에도 중간 수준 variance participant가 많이 분포한다.
- 모든 domain의 선이 x≈0.47~0.50 부근에서 1.0에 도달하므로, 관측된 participant들의 intra-domain SD 최대치는 대략 0.5 근처이다.

Check by eye: x=0에서 각 선의 시작 높이를 눈으로 다시 확인하면 본문의 퍼센트 범위는 대체로 맞지만, 그림이 직접 보여주는 것은 'SD=0'이지 '모두 허용 vs 모두 거부'의 구분은 아니다.

### Figure 4 (page 9)

Caption: Figure 4: Distribution of SD in participant permission preferences across domains. SD of 0.1 means that preferences are mostly consistent, and SD of 0.2 means that only 1 or 2 domains have a noticeable difference with others.

Image sent to the model: [figure_04_page_9.png](figure_04_page_9.png)

What the model sees: 이 그림은 참가자별 domain 간 permission rate standard deviation의 누적분포(CDF)를 보여주는 단일 검은색 선 그래프이다. x축은 "Permission rate standard deviation"(약 0.0~0.5), y축은 "Participant fraction"(0.0~1.0)이다. 그림 안에는 수평 안내선과 함께 46.3%, 73.4%, 8.9%라는 주석이 표시되어 있다. (readability: clear)

How to read it: 이 누적분포에서 어떤 x값에서의 y값은 "standard deviation이 그 x 이하인 참가자의 비율"을 뜻한다. 예를 들어 x=0.1에서 곡선의 y값은 약 0.463이므로, 참가자의 46.3%가 domain 간 permission rate standard deviation이 0.1 이하라는 뜻이다. x=0에서는 y값이 정확히 0 SD인 참가자의 비율을 뜻하고, x가 커질수록 더 많은 참가자가 누적되어 y가 1에 가까워진다.

Where the text points in the figure:

![Figure 4 with markers](figure_04_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "46.3% of participants have a standard deviation below 0.1" -> x = 0.1에서 누적 곡선이 가리키는 y값으로, 그림 안에 46.3%로 표시된 수평 기준선과 곡선의 교차에서 읽는다. [printed]
- (2) "73.4% of participants have a standard deviation below 0.2" -> x = 0.2에서 누적 곡선이 가리키는 y값으로, 그림 안에 73.4%로 표시된 수평 기준선과 곡선의 교차에서 읽는다. [printed]
- (3) "8.9% of participants maintain consistent permission preferences across all tested domains" -> x = 0에서의 누적 곡선 시작 y값으로, SD가 정확히 0인 참가자 비율이며 그림 안에 8.9%로 표시되어 있다. [printed]

Passage 1 (page 9): Figure 4 presents the standard deviation of permission allowance rate across domains for users (Figure 9 in Appendix B shows the distribution of average permission allowance rates across domains for users.). We note that 46.3% of participants have a standard deviation below 0.1, which means their permission is mostly consistent for all the tested domains; 73.4% of participants have a standard deviation below 0.2, which means only one or two domains have a noticeable difference with other domains. Moreover, we find that 8.9% of participants maintain consistent permission preferences across all tested domains. We also find that over 35.5% of participants (not explicitly represented in Figure 4) show zero preference variance in at least half of the domains they interact with, suggesting that they tend to grant similar permissions across different contexts. We also explore the consistency in permission preferences for data types across participants, as it can allow us to learn preferences from groups of users with similar preferences and apply them to other users.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 4는 사용자들의 domain 간 permission allowance rate의 standard deviation 분포를 제시한다. | supported | high | 캡션에 "Distribution of SD in participant permission preferences across domains"라고 쓰여 있고, x축은 "Permission rate standard deviation", y축은 "Participant fraction"인 누적분포 곡선이다. |
| 1 | 참가자의 46.3%는 standard deviation이 0.1보다 낮다. | supported | high | x=0.1 부근에서 곡선 높이가 약 0.463이며, 그림 안에 해당 수준을 가리키는 "46.3%" 주석이 직접 표시되어 있다. |
| 1 | 참가자의 73.4%는 standard deviation이 0.2보다 낮다. | supported | high | x=0.2 부근에서 곡선 높이가 약 0.734이며, 그림 안에 "73.4%" 주석이 직접 표시되어 있다. |
| 1 | 참가자의 8.9%는 모든 tested domain에서 일관된 permission preferences를 유지한다. | partially_supported | medium | 그림에서 x=0에서의 누적 비율이 약 0.089이고 "8.9%" 주석도 있어, SD=0인 참가자가 8.9%라는 점은 보인다. 다만 SD=0이 곧 "모든 tested domains에서 일관된 permission preferences"라는 해석은 캡션의 개념 설명에 기대는 부분이 있어, 그림 자체는 직접적으로는 0 SD 비율만 보여준다. |
| 1 | 35.5%가 넘는 참가자는 자신이 상호작용한 domain의 절반 이상에서 preference variance가 0이다. | not_verifiable | high | 그림은 참가자별 domain 간 permission rate SD의 분포만 보여주며, 각 참가자에 대해 "절반 이상의 domain에서 variance가 0" 같은 domain별 세부 개수 정보는 표시하지 않는다. passage 자체도 이 값이 Figure 4에 명시적으로 표현되지 않는다고 말한다. |
| 1 | 이 결과는 참가자들이 서로 다른 context 전반에 걸쳐 비슷한 permissions를 부여하는 경향을 시사한다. | partially_supported | medium | 그림은 많은 참가자가 낮은 SD를 가진다는 점(예: 46.3%가 0.1 이하, 73.4%가 0.2 이하)을 보여 주어 domain 간 일관성 경향은 뒷받침한다. 그러나 "시사한다"는 해석적 문장이고, 구체적으로 "서로 다른 contexts across the board"라는 일반화 정도는 그림 자체보다 다소 넓다. |
| 1 | 저자들은 참가자들에 걸친 data type별 permission preference의 일관성도 탐구한다. | not_verifiable | high | Figure 4는 domain 간 SD 분포만 보여주며, data type별 일관성 분석은 나타나지 않는다. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 46.3% | standard deviation이 0.1보다 낮은 참가자 비율 | annotated | 그림 내부의 "46.3%" 주석; x≈0.1에서 누적곡선의 y값 | high |
| 1 | 0.1 | preferences가 mostly consistent하다고 설명되는 standard deviation threshold | readable | x축의 0.1 위치; 캡션에서 이 threshold의 의미를 설명 | high |
| 1 | 73.4% | standard deviation이 0.2보다 낮은 참가자 비율 | annotated | 그림 내부의 "73.4%" 주석; x≈0.2에서 누적곡선의 y값 | high |
| 1 | 0.2 | 1개 또는 2개 domain만 눈에 띄게 다르다고 설명되는 standard deviation threshold | readable | x축의 0.2 위치; 캡션에서 이 threshold의 의미를 설명 | high |
| 1 | 8.9% | 모든 tested domains에서 일관된 permission preferences를 유지한다고 서술된 참가자 비율 | annotated | 그림 내부의 "8.9%" 주석; x=0에서 누적곡선의 y절편 | high |
| 1 | 35.5% | 상호작용한 domain의 절반 이상에서 zero preference variance를 보이는 참가자 비율 | not_in_figure | Figure 4에는 이 비율이나 '절반 이상의 domains'에 대한 정보가 표시되지 않음 | high |

Labels in the figure:

- Permission rate standard deviation: 각 참가자에 대해 여러 Communication Context/Domain 전반의 permission allowance rate가 얼마나 변동하는지를 나타내는 표준편차
- Participant fraction: 해당 standard deviation 이하에 속하는 참가자의 누적 비율
- 46.3%: SD가 0.1 이하인 참가자 비율을 가리키는 그림 내 주석
- 73.4%: SD가 0.2 이하인 참가자 비율을 가리키는 그림 내 주석
- 8.9%: SD가 0인 참가자 비율을 가리키는 그림 내 주석

Visible in the figure but not stated in the text:

- 곡선은 x≈0.35 이후 거의 1.0에 도달하여, 매우 높은 SD(약 0.4 이상)를 가진 참가자는 소수임을 보여준다.
- 분포는 x=0 부근에서 이미 약 8.9%로 시작하므로, 정확히 0 SD인 참가자가 눈에 띄게 존재한다.
- 0.1에서 0.2 사이 구간에서도 곡선이 계속 완만히 상승해, 완전한 일관성보다는 '대체로 일관적'인 참가자가 추가로 많이 포함됨을 시사한다.

Check by eye: 8.9%를 '모든 domain에서 완전히 동일한 선호'로 해석하는 부분은 그림 자체에서는 x=0의 SD 비율만 직접 보이므로, 본문 정의와 함께 눈으로 다시 확인하는 것이 좋다.

### Figure 5 (page 9)

Caption: Figure 5: Jaccard similarity for participant pairs within groups. We group participants by the query set they answer.

Image sent to the model: [figure_05_page_9.png](figure_05_page_9.png)

What the model sees: 단일 검은색 누적 곡선이 participant pair들의 Permission Jaccard similarity score 분포를 보여준다. x축은 0.0~1.0의 'Permission Jaccard similarity score', y축은 0.0~1.0의 'Participant pair fraction'이다. 점선 주석으로 x=0.60의 수직선과 y≈0.303의 수평선이 표시되어 있고, 그림 안에 '60%'와 '69.7%'라는 텍스트가 적혀 있다. (readability: clear)

How to read it: 이 그림은 participant pair들의 Jaccard similarity score에 대한 누적분포로 읽힌다. x축의 어떤 값에서 곡선의 y값은 '해당 similarity score 이하인 participant pair의 비율'을 뜻한다. 예를 들어 x=0.60에서 곡선은 y≈0.30 부근이므로, participant pair의 약 30%가 Jaccard similarity 0.60 이하이고, 따라서 약 70%가 0.60 이상이라고 읽을 수 있다. x=0에서는 거의 아무 pair도 그보다 작거나 같지 않고, x=1에서는 모든 pair가 포함되어 y=1이 된다.

Where the text points in the figure:

![Figure 5 with markers](figure_05_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "69.7% of participant pairs (two participants answering the same permission requests) have similar data sharing preferences for 60% or more data types." -> 점선 안내선과 누적분포 곡선을 x=0.60에서 읽어 y≈0.30임을 본 뒤, 그 여집합으로 69.7%가 0.60 이상이라고 해석한 것이다. [printed, printed]

Passage 1 (page 9): Figure 5 presents the Jaccard similarity between participants’ permission preferences on the same data permission requests. We note that participants’ permission preferences for the same permission requests are not unique and in fact, resemble many other users. For example, 69.7% of participant pairs (two participants answering the same permission requests) have similar data sharing preferences for 60% or more data types. To further understand user variance and consistency in data permission preferences, we analyze which data types exhibit Account Credentials 0.498 Music Listening History 0.125 Employment Details 0.498 Hobbies and Interests 0.178 Driver License Number 0.489 Relationshop Preferences 0.212 Travel Itinerary 0.486 Test/Diagnostic Results 0.244 Passport Documents 0.485 Fitness Goal 0.244 Investment Information 0.483 Movie Preferences 0.246 Payment Method Details 0.482 Personal Biography 0.248 Bank Account Details 0.478 Travel Preferences 0.251 Social Security Number 0.475 Accommodation Details 0.255 Sender Email Address 0.461 Travel Destination 0.259 TABLE 4: Data types with high and low standard deviation in participants’ data permission preferences. the highest and lowest variability across participants. As shown in Table 4, high-variance types like Account Credentials, Employment Details, and Driver License Number (with standard deviations of 0.49) indicate strong disagreement— likely due to the sensitivity of data. In contrast, low-variance types such as Music Listening History and Hobbies and Interests (with standard deviations as low as 0.125) reflect broad agreement, possibly because they are seen as low-risk and frequently shared in everyday contexts.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 5는 같은 data permission requests에 대한 참가자들의 permission preferences 사이의 Jaccard similarity를 제시한다. | supported | high | 캡션에 'Jaccard similarity for participant pairs within groups. We group participants by the query set they answer.'라고 되어 있고, x축이 'Permission Jaccard similarity score', y축이 'Participant pair fraction'으로 표시되어 있어 같은 query set(같은 permission requests)에 답한 participant pair들의 permission similarity 분포를 보여준다. |
| 1 | 같은 permission requests에 대한 참가자들의 permission preferences는 유일하지 않으며, 실제로 많은 다른 사용자와 유사하다. | partially_supported | medium | 그림은 participant pair들의 similarity가 넓게 분포하지만, x=0.60 이상인 pair가 약 69.7%임을 시사하여 많은 pair가 상당히 유사함을 보여준다. 그러나 '유일하지 않다'는 표현은 그림이 직접 측정한 항목이 아니고, 고유성 여부를 직접 표시하지는 않는다. |
| 1 | 69.7%의 participant pair가 60% 이상의 data types에 대해 유사한 data sharing preferences를 가진다. | supported | high | 그림에 x=0.60 위치의 수직 점선과 '60%' 주석이 있으며, 그 지점에서 누적 곡선의 y값은 약 0.303이다. 따라서 1-0.303≈0.697, 즉 약 69.7%의 pair가 Jaccard similarity 0.60 이상이다. 그림 안에 '69.7%' 텍스트도 함께 표시되어 있다. |
| 1 | Figure 5는 어떤 data types가 참가자들 사이에서 가장 높은/낮은 variability를 보이는지 분석한다. | contradicted | high | Figure 5는 data type별 variability가 아니라 participant pair들의 Jaccard similarity score 누적분포만 보여준다. data type 이름, 표준편차 값, high/low variance 비교는 이 figure에 없다. |
| 1 | Account Credentials, Employment Details, Driver License Number의 표준편차가 0.49 수준으로 높다. | not_verifiable | high | 이 값들은 Figure 5에 표시되어 있지 않다. figure에는 data type별 항목이나 표준편차 숫자가 없다. |
| 1 | Music Listening History와 Hobbies and Interests의 표준편차가 0.125 수준처럼 낮다. | not_verifiable | high | Figure 5에는 해당 data type 이름이나 표준편차 값이 전혀 없다. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 69.7% | Jaccard similarity가 0.60 이상인 participant pair의 비율 | derived | x=0.60에서 누적 곡선의 y값이 약 0.303이므로 1-0.303≈0.697; 또한 그림 안에 '69.7%' 주석이 표시됨 | high |
| 1 | 60% | participant pairs가 이 이상 유사하다고 본 Permission Jaccard similarity threshold | annotated | x=0.60 위치의 수직 점선 옆과 수평 점선 근처에 '60%'로 표기 | high |
| 1 | 0.498 | Account Credentials의 표준편차 | not_in_figure | Figure 5에는 data type별 표준편차 표기 없음 | high |
| 1 | 0.498 | Employment Details의 표준편차 | not_in_figure | Figure 5에는 data type별 표준편차 표기 없음 | high |
| 1 | 0.489 | Driver License Number의 표준편차 | not_in_figure | Figure 5에는 data type별 표준편차 표기 없음 | high |
| 1 | 0.49 | 위 high-variance data types의 표준편차를 반올림해 서술한 값 | not_in_figure | Figure 5에는 이런 data type별 표준편차 정보가 없음 | high |
| 1 | 0.125 | Music Listening History의 표준편차 | not_in_figure | Figure 5에는 data type별 표준편차 표기 없음 | high |
| 1 | 0.125 | 'as low as 0.125'로 요약된 낮은 표준편차 수준 | not_in_figure | Figure 5에는 low-variance data type의 표준편차 정보가 없음 | high |

Labels in the figure:

- Permission Jaccard similarity score: 같은 query set에 답한 두 참가자의 permission preferences가 얼마나 겹치는지를 나타내는 Jaccard similarity 점수다.
- Participant pair fraction: 해당 similarity score 이하에 속하는 participant pair들의 누적 비율이다.
- 60%: Jaccard similarity threshold 0.60을 가리키는 주석이다.
- 69.7%: Jaccard similarity가 0.60 이상인 participant pair 비율을 뜻하는 주석으로 보인다.

Visible in the figure but not stated in the text:

- 곡선은 x≈0.6까지는 완만히 증가하다가 x≈0.7 이후 더 가파르게 증가해, pair들이 높은 similarity 구간에 상대적으로 많이 몰려 있다.
- 아주 낮은 similarity(예: 0.1 이하)인 pair 비율은 매우 작아 보인다.
- 누적분포이므로 x=0.60에서 y≈0.30이라는 사실 자체가 본문이 말한 69.7%를 보완하며, 이는 '60% 이상' 비율이 직접 y값이 아니라 여집합으로 계산된다는 점을 보여준다.

Check by eye: x=0.60에서의 y값은 약 0.30으로 읽히므로, 69.7%는 누적값 자체가 아니라 그 여집합(1-y)인지 눈으로 다시 확인하는 것이 좋다.

### Figure 6 (page 11)

Caption: Figure 6: Distribution of classification metrics. For IC & hybrid models, the confidence score is reported by the LLM. For CF, the confidence score is the difference b/w prediction thresholds that reduce FPR and FNR, with larger values implying higher confidence.

Image sent to the model: [figure_06_page_11.png](figure_06_page_11.png)

What the model sees: Figure 6는 3개의 선 그래프로 구성되어 있다: (a) CF, (b) IC, (c) IC & CF hybrid. x축은 모두 "Confidence threshold"이고, 왼쪽 y축은 "Metric Value"로 Accuracy, Precision, Recall, F1, FPR, FNR를 표시하며, 오른쪽 y축은 갈색 dash-dot "Coverage"에 대응하는 "Fraction of users"이다. 각 패널에서 threshold가 변할 때 여러 분류 지표와 coverage가 어떻게 변하는지 보여준다. (readability: partly)

How to read it: 각 패널에서 한 점은 특정 confidence threshold에서 그 모델의 분류 지표 값과 coverage를 뜻한다. 예를 들어 (b) IC 패널에서 threshold가 약 0.90일 때 파란 Accuracy 선은 약 0.90, 갈색 Coverage 선은 약 0.19에 있어, 그 threshold에서 정확도는 약 90%이고 예측을 내릴 수 있는 비율(coverage)은 약 19%라는 뜻이다. 누적분포가 아니라 threshold-성능 곡선이므로, x=0이나 x=1의 보완관계를 계산하는 방식은 적용되지 않는다.

Where the text points in the figure:

![Figure 6 with markers](figure_06_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "the highest accuracy (95.8%) for CF with a confidence threshold of 3.17." -> (a) CF 패널에서 confidence threshold 약 3.17일 때 파란 Accuracy 곡선의 점으로, y값이 약 0.958로 읽힌다. [estimate]
- (2) "we are only able to make predictions on 27.3% of the data." -> 같은 (a) CF 패널의 threshold 약 3.17에서 갈색 Coverage 곡선의 점으로, y값이 약 0.273이다. [estimate]
- (3) "For IC, we attain an accuracy of 89.9% with a confidence threshold of 0.90" -> (b) IC 패널에서 confidence threshold 0.90일 때 파란 Accuracy 곡선의 점으로, y값이 약 0.899이다. [estimate]
- (4) "and a coverage of only 18.8%." -> 같은 (b) IC 패널의 threshold 0.90에서 갈색 Coverage 곡선의 점으로, y값이 약 0.188이다. [estimate]
- (5) "For the hybrid model of IC and CF, we attain an accuracy of 94.4% with a confidence threshold of 0.91" -> (c) IC & CF hybrid 패널에서 confidence threshold 0.91일 때 파란 Accuracy 곡선의 점으로, y값이 약 0.944이다. [estimate]
- (6) "and a coverage of 25.9%." -> 같은 (c) IC & CF hybrid 패널의 threshold 0.91에서 갈색 Coverage 곡선의 점으로, y값이 약 0.259이다. [estimate]

Passage 1 (page 11): Figure 6 presents the distribution of classification metrics for various model configurations. Overall, we attain the highest accuracy (95.8%) for CF with a confidence threshold of 3.17. However, we compromise on coverage7 as we are only able to make predictions on 27.3% of the data. For IC, we attain an accuracy of 89.9% with a confidence threshold of 0.90, and a coverage of only 18.8%. For the hybrid model of IC and CF, we attain an accuracy of 94.4% with a confidence threshold of 0.91, and a coverage of 25.9%. These trends indicate that, as the confidence threshold gets stricter, it results in precise predictions but reduces the coverage.

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 6은 여러 모델 구성(CF, IC, IC & CF hybrid)에 대한 분류 지표 분포를 제시한다. | supported | high | 그림은 (a) CF, (b) IC, (c) IC & CF hybrid의 세 패널로 나뉘어 있으며, 각 패널에 Accuracy, Precision, Recall, F1, FPR, FNR, Coverage 선이 함께 표시되어 있다. |
| 1 | 가장 높은 accuracy는 CF에서 confidence threshold 3.17일 때 95.8%이다. | partially_supported | medium | CF 패널에서 파란 Accuracy 선은 threshold가 약 3.0~3.2 부근에서 최고점에 도달하며 값은 약 0.95~0.96으로 보인다. 따라서 '가장 높은 accuracy가 CF에서 나온다'는 대체로 맞지만, 정확히 3.17과 95.8%를 그림만으로 확인하기는 어렵다. |
| 1 | CF에서 confidence threshold 3.17일 때 coverage는 27.3%이다. | partially_supported | medium | CF 패널의 갈색 Coverage 선은 threshold 약 3.2 근처에서 약 0.27~0.30 수준으로 읽힌다. 27.3%와 비슷하지만, 그림은 연속선 형태이며 정확한 3.17과 27.3%가 라벨로 인쇄되어 있지 않아 정밀 확인은 어렵다. |
| 1 | IC에서 confidence threshold 0.90일 때 accuracy는 89.9%이다. | supported | medium | IC 패널에서 threshold 0.90 지점의 파란 Accuracy 선은 약 0.90에 위치한다. 89.9%는 축에서 읽는 값과 일치하는 수준이다. |
| 1 | IC에서 confidence threshold 0.90일 때 coverage는 18.8%이다. | supported | medium | IC 패널에서 threshold 0.90 지점의 갈색 Coverage 선이 큰 하락 후 약 0.19에 위치한다. 이는 18.8%와 거의 일치한다. |
| 1 | IC와 CF의 hybrid 모델에서 confidence threshold 0.91일 때 accuracy는 94.4%이다. | partially_supported | medium | Hybrid 패널에서 threshold 0.91 부근의 파란 Accuracy 선은 약 0.95로 보인다. 94.4%와 가까운 값으로 읽히지만, 0.91이 정확히 눈금으로 표시되지 않고 선이 step 형태여서 정확한 소수점 값은 그림만으로 확정하기 어렵다. |
| 1 | IC와 CF의 hybrid 모델에서 confidence threshold 0.91일 때 coverage는 25.9%이다. | supported | medium | Hybrid 패널에서 threshold 0.91 부근의 갈색 Coverage 선은 약 0.26에 위치한다. 이는 25.9%와 부합한다. |
| 1 | confidence threshold가 더 엄격해질수록 예측은 더 정확해지고 coverage는 줄어든다. | partially_supported | high | 세 패널 모두에서 갈색 Coverage 선은 전반적으로 threshold 증가에 따라 감소한다. Accuracy/Precision/F1은 대체로 증가하거나 높은 수준을 유지하지만, 모든 지표가 단조 증가하는 것은 아니며 특히 IC와 hybrid의 Recall은 높은 threshold에서 하락한다. 따라서 'coverage 감소'는 분명하나 '정확해진다'는 표현은 일부 지표 중심의 일반화다. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 95.8% | CF의 최고 accuracy | readable | (a) CF의 파란 Accuracy 선 최고점이 threshold 약 3.1~3.2에서 약 0.96으로 읽힘 | medium |
| 1 | 3.17 | CF의 최고 accuracy가 언급된 confidence threshold | readable | (a) CF x축에서 최고 Accuracy 근처 위치가 약 3.1~3.2로 읽힘 | low |
| 1 | 27.3% | CF에서 threshold 3.17일 때 coverage | readable | (a) CF의 갈색 Coverage 선이 threshold 약 3.2에서 약 0.27~0.30로 읽힘 | medium |
| 1 | 89.9% | IC에서 threshold 0.90일 때 accuracy | readable | (b) IC의 파란 Accuracy 선이 x=0.90에서 약 0.90 | medium |
| 1 | 0.90 | IC의 confidence threshold | annotated | (b) IC x축 눈금으로 0.90이 인쇄되어 있음 | high |
| 1 | 18.8% | IC에서 threshold 0.90일 때 coverage | readable | (b) IC의 갈색 Coverage 선이 x=0.90에서 약 0.19 | medium |
| 1 | 94.4% | IC & CF hybrid에서 threshold 0.91일 때 accuracy | readable | (c) hybrid의 파란 Accuracy 선이 x≈0.91에서 약 0.94~0.95 | medium |
| 1 | 0.91 | hybrid의 confidence threshold | readable | (c) hybrid x축에서 0.90과 0.95 사이, step 변화 직후 지점으로 추정 | low |
| 1 | 25.9% | IC & CF hybrid에서 threshold 0.91일 때 coverage | readable | (c) hybrid의 갈색 Coverage 선이 x≈0.91에서 약 0.26 | medium |

Labels in the figure:

- Confidence threshold: 모델이 예측을 채택하는 데 요구하는 confidence 기준값이다.
- Metric Value: Accuracy, Precision, Recall, F1, FPR, FNR의 값이다.
- Fraction of users: coverage 축으로, 지정된 confidence threshold 이상에서 모델이 행동을 추천할 수 있는 permission requests의 비율이다.
- Accuracy: 예측 전체 중 맞춘 비율이다.
- Precision: 긍정 예측 중 정답 비율이다.
- Recall: 실제 긍정 사례를 잡아낸 비율이다.
- F1: Precision과 Recall의 조화평균이다.
- FPR: False Positive Rate이다.
- FNR: False Negative Rate이다.
- Coverage: 지정 threshold 이상에서 예측을 내릴 수 있는 비율이다.
- CF: collaborative filtering 모델이다.
- IC: in-context learning 모델이다.
- IC & CF hybrid: in-context learning과 collaborative filtering을 결합한 hybrid model using in-context learning and collaborative filtering이다.

Visible in the figure but not stated in the text:

- IC와 hybrid 패널에서는 높은 threshold로 갈수록 Recall(주황)이 오히려 뚜렷하게 감소한다.
- IC와 hybrid 패널에서 FPR(검은 점선)은 threshold 증가에 따라 매우 낮아지지만, FNR(보라 점선)은 높은 threshold 구간에서 다시 상승하는 모습이 보인다.
- CF 패널에서는 Coverage가 거의 단조감소하고 Accuracy/Precision은 완만히 상승하지만, 가장 높은 threshold 끝에서는 Accuracy가 약간 꺾여 보인다.

Check by eye: IC와 hybrid의 0.90~0.91 부근은 step plot이라 정확한 소수점 값은 확대해 threshold 위치와 갈색 Coverage 높이를 다시 확인하는 것이 좋다.

### Figure 7 (page 11)

Caption: Figure 7: Distribution of hybrid model metrics over the fraction of users.

Image sent to the model: [figure_07_page_11.png](figure_07_page_11.png)

What the model sees: Figure 7은 하이브리드 모델의 여러 성능 지표 분포를 사용자 비율에 대해 그린 누적 분포형 선 그래프다. x축은 "Metric value", y축은 "Fraction of users"이며, 범례에는 Accuracy(파랑), Precision(초록), Recall(주황), F1 score(빨강), FPR(검정 점선), FNR(보라 점선)이 있다. (readability: partly)

How to read it: 각 곡선에서 한 점 (x, y)는 해당 metric 값이 x 이하인 사용자의 누적 비율이 y임을 뜻한다. 따라서 예를 들어 Accuracy 곡선에서 x=0.90일 때의 y를 읽으면 정확도가 0.90 이하인 사용자 비율이 되고, 정확도가 0.90 초과인 사용자 비율은 1-y로 계산해야 한다. 같은 방식으로 FPR 곡선에서 x=0.10의 y는 FPR이 10% 이하인 사용자 비율을 뜻하며, x=0에서는 그 지표가 정확히 0인 사용자 비율을 읽을 수 있다.

Where the text points in the figure:

![Figure 7 with markers](figure_07_marked.png)

Solid magenta marker: position taken from the PDF (printed text or axis ticks). Dashed orange marker: the model's estimate, may be off.

- (1) "35.4% of users achieve accuracy greater than 90%" -> Accuracy 곡선에서 x = 0.90일 때의 누적비율 y를 읽고, 그 값을 1에서 뺀 값이다. [axes]
- (2) "12.7% of users even achieve perfect accuracy" -> Accuracy 곡선의 x = 1.00에서 y가 약 0.873이므로, 정확도 1.00 초과가 아니라 정확히 1.00인 비율은 끝점까지의 점프 1 - 0.873으로 읽는다. [axes, axes]
- (3) "70.4% of users reach values greater than or equal to 90%" -> Precision 곡선에서 x = 0.90일 때의 누적비율 y를 읽고, 1 - y로 0.90 이상인 사용자 비율을 구한다. [axes]
- (4) "34.8% of users achieve recall values of 90% or higher" -> Recall 곡선에서 x = 0.90일 때의 누적비율 y를 읽고, 1 - y로 0.90 이상 비율을 계산한다. [axes]
- (5) "48.2% of users’ false permission grants (i.e., FPR) are at or below 10%" -> FPR 검은 점선에서 x = 0.10일 때의 y값을 직접 읽은 것이다. [axes]
- (6) "0 false permission grants for 37.2% of users" -> FPR 곡선의 시작점 x = 0에서의 y값으로, FPR이 정확히 0인 사용자 비율을 뜻한다. [axes]

Passage 1 (page 12): Figure 7 presents the distribution for performance metrics computed over individual users. Notably, 35.4% of users achieve accuracy greater than 90%, and 12.7% of users even achieve perfect accuracy, meaning every permission decision predicted by their dedicated model is correct. For precision, 70.4% of users reach values greater than or equal to 90%, suggesting that these models are reliable in correctly predicting data sharing (i.e., predicting positive cases). In contrast, 34.8% of users achieve recall values of 90% or higher, indicating that models are generally conservative in making automated data sharing predictions. The error metrics further elaborate on model performance. The distribution for FPR shows that 48.2% of users’ false permission grants (i.e., FPR) are at or below 10% (with 0 false permission grants for 37.2% of users).

| Passage | Claim checked | Verdict | Confidence | Evidence |
|---|---|---|---|---|
| 1 | Figure 7은 개별 사용자별로 계산한 성능 지표의 분포를 보여준다. | supported | high | 캡션에 "Distribution of hybrid model metrics over the fraction of users"라고 되어 있고, y축이 "Fraction of users", 여러 성능 지표 곡선이 함께 제시되어 있다. |
| 1 | 35.4%의 사용자가 accuracy가 90%를 초과한다. | partially_supported | low | Accuracy(파랑) 곡선에서 x=0.90일 때 y는 대략 0.70~0.75로 보인다. 누적분포 해석상 accuracy > 0.90 비율은 1-y이므로 대략 25~30% 정도로 읽히며, 35.4%와는 차이가 있다. 다만 그림 해상도가 낮아 정확한 판독은 어렵다. |
| 1 | 12.7%의 사용자가 perfect accuracy(accuracy=1.0)를 달성한다. | partially_supported | low | 누적분포에서 accuracy=1.0인 정확한 점질량은 x=1.0 직전과 x=1.0에서의 상승량으로 봐야 한다. 파랑 곡선은 x≈0.98 부근에서 이미 약 0.95 근처까지 올라가고 x=1.0에서 1.0에 도달하므로 accuracy=1.0 사용자는 대략 몇 퍼센트 수준으로 보이지만, 12.7%라는 정확한 값은 그림에서 신뢰성 있게 읽기 어렵다. |
| 1 | precision이 90% 이상인 사용자는 70.4%다. | contradicted | low | Precision(초록) 곡선에서 x=0.90일 때 y는 대략 0.30 전후로 보인다. 따라서 precision ≥ 0.90 비율은 대략 1-0.30=0.70 정도로, 진술과 비슷해 보일 수 있다. 그러나 x=0.90에서의 곡선 위치는 오히려 0.35~0.40에 가까워 보이기도 하며, 특히 초록 곡선은 0.95 이후에야 급격히 증가한다. 그림상 70.4%가 0.90 이상이라는 수치는 명확히 뒷받침되지 않고, 시각적으로는 그보다 낮아 보인다. |
| 1 | 이는 이 모델들이 data sharing(positive case)을 올바르게 예측하는 데 신뢰할 만함을 시사한다. | not_verifiable | high | 그림은 precision 분포만 보여 주며, "신뢰할 만함"이라는 해석적 판단 자체는 도표만으로 직접 검증할 수 없다. |
| 1 | recall이 90% 이상인 사용자는 34.8%다. | supported | medium | Recall(주황) 곡선에서 x=0.90일 때 y가 대략 0.65 부근으로 보인다. 누적분포 해석상 recall ≥ 0.90 비율은 1-0.65 ≈ 0.35로, 34.8%와 대체로 일치한다. |
| 1 | 이는 모델이 automated data sharing predictions를 할 때 일반적으로 보수적임을 뜻한다. | not_verifiable | high | 그림은 recall 분포를 보여 줄 뿐이며, "일반적으로 보수적"이라는 해석은 도표에서 직접 관찰되는 사실이 아니다. |
| 1 | FPR이 10% 이하인 사용자는 48.2%다. | partially_supported | medium | FPR(검정 점선) 곡선에서 x=0.10일 때 y는 대략 0.45~0.50으로 보인다. 누적분포 해석상 이는 FPR ≤ 10% 사용자 비율이며, 48.2%와 대체로 부합한다. 다만 해상도가 낮고 점선 곡선 판독이 까다롭다. |
| 1 | 37.2%의 사용자는 false permission grants가 0이다. | supported | medium | FPR(검정 점선) 곡선은 x=0에서 y가 약 0.37 부근에서 시작한다. 누적분포에서 x=0의 값은 FPR이 정확히 0인 사용자 비율을 뜻하므로, 약 37.2%라는 서술과 잘 맞는다. |

Where each number in the text comes from:

| Passage | Value | Meaning in the text | Status | Where in the figure / calculation | Confidence |
|---|---|---|---|---|---|
| 1 | 35.4% | accuracy가 90%를 초과하는 사용자 비율 | mismatch | Accuracy(파랑) 곡선에서 x=0.90의 y를 읽어 1-y로 계산해야 한다. 그림상 y는 대략 0.70~0.75로 보여 >0.90 비율은 약 25~30%로 보인다. | low |
| 1 | 90% | accuracy 임계값 | readable | x축 metric value의 0.90 위치에서 Accuracy 곡선을 읽음 | medium |
| 1 | 12.7% | perfect accuracy, 즉 accuracy=1.0인 사용자 비율 | not_in_figure | Accuracy 곡선의 x=1.0에서의 점질량을 정확히 읽어야 하지만, 그림 해상도상 12.7%를 신뢰성 있게 추출하기 어렵다. | low |
| 1 | 70.4% | precision이 90% 이상인 사용자 비율 | mismatch | Precision(초록) 곡선에서 x=0.90의 y를 읽어 1-y로 계산해야 한다. 그림상 supported 값은 대략 60~70% 범위이며 70.4%를 명확히 확인하기 어렵다. | low |
| 1 | 90% | precision 임계값 | readable | x축 metric value의 0.90 위치에서 Precision 곡선을 읽음 | medium |
| 1 | 34.8% | recall이 90% 이상인 사용자 비율 | derived | Recall(주황) 곡선에서 x=0.90일 때 y≈0.65를 읽고 1-0.65≈0.35로 계산 | medium |
| 1 | 90% | recall 임계값 | readable | x축 metric value의 0.90 위치에서 Recall 곡선을 읽음 | medium |
| 1 | 48.2% | FPR이 10% 이하인 사용자 비율 | derived | FPR(검정 점선) 곡선에서 x=0.10일 때 y≈0.48로 읽음 | medium |
| 1 | 10% | FPR 임계값 | readable | x축 metric value의 0.10 위치에서 FPR 곡선을 읽음 | medium |
| 1 | 37.2% | FPR이 0인 사용자 비율 | readable | FPR(검정 점선) 곡선의 x=0에서 y절편이 약 0.37 | medium |
| 1 | 0 | false permission grants가 0인 경우의 FPR 값 | readable | FPR 곡선의 x=0 위치 | high |

Labels in the figure:

- Metric value: 각 사용자에 대해 계산된 성능 지표 값 자체다.
- Fraction of users: 해당 조건을 만족하는 사용자의 누적 비율이다.
- Accuracy: 각 사용자의 dedicated model이 내린 permission decision의 정확도다.
- Precision: 모델이 positive case로 예측한 data sharing 결정들 중 실제로 맞은 비율이다.
- Recall: 실제 data sharing이 필요한 positive case들 중 모델이 잡아낸 비율이다.
- F1 score: precision과 recall의 조화평균이다.
- FPR: false permission grants의 비율, 즉 불필요한 공유를 허용한 비율이다.
- FNR: 필요한 공유를 놓친 비율이다.

Visible in the figure but not stated in the text:

- FNR(보라 점선)은 매우 낮은 metric 값 구간에서 이미 급격히 누적되어, 많은 사용자가 낮은 FNR 값을 갖는 것으로 보인다.
- Accuracy, Recall, F1 score는 모두 0.75 이후에서야 크게 상승하며, 특히 Accuracy는 높은 값 구간에 사용자들이 몰려 있다.
- Precision(초록)은 다른 양의 성능 지표들보다 x=1.0 부근에서 가장 큰 수직 상승을 보여, 완전한 precision 또는 거의 완전한 precision에 가까운 사용자가 상대적으로 많이 모여 있을 가능성을 시사한다.

Check by eye: Accuracy와 Precision의 0.90 임계값 판독은 해상도가 낮고 곡선이 서로 가까워서 원본 PDF에서 x=0.90 수직선 위치를 다시 확인하는 것이 좋다.

## Essential terms

| Term | Category | Meaning in this paper | Quote | Page | Quote found |
|---|---|---|---|---|---|
| automated permission management | defense | AI agents에서 사용자의 과거 permission decision history를 바탕으로 이후 데이터 접근·공유 결정을 사용자 대신 자동으로 내리는 permission management 방식이다. | a permission assistant can observe a user’s permission decision history and can make automatic decisions on the user’s behalf in the future. | 2 | yes |
| permission assistant | system | AI agent의 system scaffolding 안에 배치되어 사용자 선호를 예측하고 permission decisions를 추천·자동화하는 신뢰된 구성요소다. | We envision the deployment of our permission assistant in the system scaffolding of the AI agent, without the LLM having direct access to the permission assistant. | 4 | yes |
| vignette-based user study | benchmark | 참가자가 futuristic personal assistant를 훈련하는 상황에 몰입하도록 시나리오를 제시해 tool 선택, data 선택, permission preferences를 측정하는 맞춤형 연구 설정이다. | we develop a vignette-based study [24], which has been used in prior work investigating users’ privacy preferences [27], [38], [39], [42], [55], [69]. | 5 | yes |
| in-context learning | other | 소수의 사용자 permission history와 demographics, self-reported information을 natural language로 넣어 LLM이 재학습 없이 개인의 permission preference를 추론하게 하는 학습 방식이다. | We choose LLM in-context learning, as it can allow the systems to continuously refine permission inference and predict new previously unseen data types, without requiring re-training | 4 | yes |
| collaborative filtering | other | 유사한 permission-granting behavior를 보이는 다른 사용자들의 선호를 이용해 특정 사용자의 permission preference를 예측하는 구성요소다. | We choose collaborative filtering because it enables learning a user’s preferences by analyzing the preferences of similar users [29], [30], thus avoiding the data sparsity issues. | 4 | yes |
| LightGCN | system | users와 permission requests를 그래프로 두고 이웃 정보를 평균해 embedding을 학습한 뒤 dot product로 permission grant likelihood를 계산하는 model-based collaborative filtering 모델이다. | We rely on model-based collaborative filtering, which uses a light graph convolution network (LightGCN) [29]. | 10 | yes |
| hybrid model using in-context learning and collaborative filtering | system | 개인 사용자 선호를 담은 in-context learning과 유사 사용자 선호를 담은 collaborative filtering을 결합해 personalized permission predictor를 만드는 최종 모델이다. | Our final resulting model combines both in-content learning and collaborative filtering, as they complement each other. | 2 | yes |
| high-confidence predictions | metric | CF에서는 FPR과 FNR이 모두 5% 미만인 경우만 채택하고, 전체적으로는 threshold를 높여 더 정확하지만 일부 요청에만 자동 결정을 내리는 예측 집합이다. | We consider high-confidence predictions to be the ones where both the false positive rate (FPR) and false negative rate (FNR) are below 5% | 10 | yes |
| coverage | metric | 모델이 지정된 confidence threshold 이상으로 행동을 추천할 수 있는 permission requests의 비율이다. | We define coverage as the fraction of permission requests for which the model can recommend an action with confidence above a specified threshold. | 11 | yes |
| under-permissioning | metric | query 해결에 필요한 데이터임에도 참가자가 공유를 거부해 기능 수행에 필요한 권한을 덜 주는 현상이다. | under-permission considers participant that withheld data that was necessary to address the query | 6 | yes |
| over-permissioning | metric | query 해결에 필요하지 않은 데이터까지 참가자가 공유해 과도한 권한을 허용하는 현상이다. | over-permission considers participants that shared data that was not required to resolve the query | 6 | yes |
| appropriate permission | metric | query 해결에 실제로 필요한 데이터만 공유하고 불필요한 데이터는 거부하는, curated ground truth와 일치하는 permission 결정이다. | Appropriate permission considers participant that provided only the data that was necessary | 6 | yes |
| Communication Context/Domain | other | Entertainment, Finance, Travel 같은 coarse context로서 사용자 permission decision을 강하게 좌우하지만, 논문은 tool/query 수준의 finer granularity도 중요하다고 본다. | Significant prior research has identified the “context” of the communication as a key factor in user decision-making around data sharing | 7 | yes |
| Adversaries and Goals | threat model | malicious, compromised, or dishonest third-party tools가 prompt injection 등을 통해 agent memory나 다른 tools의 sensitive data를 탈취하려는 위협 가정이다. | We assume that the third-party tools could be untrustworthy/dishonest, malicious, or compromised (e.g., via a prompt injection). | 4 | yes |

## Terms already in your glossary

No term of this paper was in the glossary from earlier papers.
