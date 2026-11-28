# Track C の先行研究

**研究上の問い**　トークンごとに駆動する LLG 状態は、同じ入出力を持つ汎用再帰状態より、過去のトークンを保持できるか。計算比較では独立マクロスピンを想定する。材料、磁場の大きさ、実時間への換算は、YIG への対応づけを行う段階で検証する。

## 原著と参照箇所

- **Chen、Song、Hirose（2025）**。薄膜の磁化ダイナミクスを使うリザバーの数値研究。物理 PDF p. 10、§V.B、式 (22)、図 8 では、過去の二つの入力の XOR を対象に、遅延ごとのテスト正答率を評価している。Track C では、まず現在のトークン検索課題を遅延別に評価し、記憶と非線形処理を同時に調べる段階で時間 XOR を参照する。[保存済み PDF](../papers/PhysRevResearch.7.013310.pdf) · [DOI](https://doi.org/10.1103/PhysRevResearch.7.013310)
- **Bal（2026、著者の技術記事）**。本文の「Training a toy autoregressive language model」では、学習した初期値から平均場の緩和を 1 ステップ適用する因果モデルで文字予測を試している。「Building modules」節では、状態を持ち越す構成も定義している。Track C では、入力から作る初期値と、前のトークンから継承する状態の寄与を区別するための参照例になる。[著者記事](https://mcbal.github.io/post/nonequilibrium-dynamics-in-spin-model-transformers/)
- **Watt、Kostylev（2020）**。YIG 遅延線にマイクロ波増幅帰還を組み合わせた実験。物理 PDF pp. 2–3、§II、図 1 で構成を確認。実デバイスに対応づける段階で、単通過伝搬と帰還で生じる記憶の寄与を分けて評価するための比較例になる。[保存済み PDF](../papers/PhysRevApplied.13.034057.pdf) · [DOI](https://doi.org/10.1103/PhysRevApplied.13.034057)

## 凍結ベースの再帰アダプターと LLG の追加文献

探索語は `frozen transformer recurrent adapter state space`、`magnetization dynamics reservoir computing LLG NARMA`、`macromagnetic simulation spin dynamics memory parity`。下記4件は PDF の表紙と該当箇所のテキストを確認した。読む順番は現在の LLG 差し替えへの近さによる。

1. **Dokme・Heck（2026）, *Selective State-Space Adaptation and Retrieval for Language Model Reasoning*.** arXiv v3、公開ページに EMNLP 2026 採択の記載。PDF pp. 3–5 の MaLoRA を優先して読む。トークンをまたぐ状態空間アダプターを、同規模の汎用再帰対照の候補として検討する。[PDF](../papers/dokme-heck-2026-selective-state-space-adaptation.pdf) · [arXiv](https://arxiv.org/abs/2607.19326v3)
2. **Mozer、Siddiqui、Sawyer、Sanyal、Liu（2026）, *Recirculation*.** arXiv v3。PDF p. 1 の概要から、凍結モデルに前トークンの内部表現を戻す方式を確認。次に循環する状態、適応予算、評価時の初期化とキャッシュを調べ、物理状態を使わない対照にできるか検討する。[PDF](../papers/mozer-2026-recirculation.pdf) · [arXiv](https://arxiv.org/abs/2608.17981v3)
3. **Furuta、Fujii、Nakajima、Tsunegi、Kubota、Suzuki、Miwa（2018）, *Macromagnetic simulation for reservoir computing utilizing spin dynamics in magnetic tunnel junctions*.** 査読版に対応する arXiv v3 を保存。PDF pp. 4–8 の短期記憶・パリティ評価を、マクロスピンで遅延別の性能を測る参考にする。[PDF](../papers/furuta-2018-macromagnetic-reservoir.pdf) · [掲載版 DOI](https://doi.org/10.1103/PhysRevApplied.10.034063)
4. **Taniguchi、Ogihara、Utsumi、Tsunegi（2022）, *Spintronic reservoir computing without driving current or magnetic field*.** 出版社 PDF。p. 5 の NARMA2 と p. 9 の計算条件を参照し、入力間隔と磁化の応答時間の比を変える試験を検討する。[PDF](../papers/taniguchi-2022-spintronic-reservoir.pdf) · [DOI](https://doi.org/10.1038/s41598-022-14738-1)

## 4本を合わせて分かること

| 比較する問い | 原著で確認した条件と結果 | Track C に移す際の限界 |
| --- | --- | --- |
| 凍結ベースに追加した履歴は役立つか | Dokme・Heck の MaLoRA はトークン間の状態空間更新で LoRA 残差を調整する。表1では、3バックボーンで状態を持たない TopLoRA を上回った。Mozer らは前トークンの活性を戻し、Gemma3 4B PT のゼロショット思考連鎖 GSM8K で貪欲生成の改善を報告した。 | いずれも LLG の固有効果を測定していない。MaLoRA と Orbit 版 LLG では残差の作り方が異なり、Recirculation の GSM8K 条件は現在の Orbit 評価とは異なる。[MaLoRA 個別レビュー](survey.md#selective-state-space-adaptation-and-retrieval-for-language-model-reasoning) · [Recirculation 個別レビュー](survey.md#recirculation)。根拠は MaLoRA の PDF pp. 3–4、図1・式(4)・表1、Recirculation の PDF pp. 14–16、図12。 |
| 磁化の履歴と非線形性はどう測るか | Furuta らは MTJ のマクロスピン数値計算で、短期記憶の復元とパリティを別々に測定した。Taniguchi らは電圧制御磁気異方性で駆動する LLG の数値計算で、パルス幅と異方性場を変えて NARMA2 の誤差を測定した。 | 両研究の入力・読み出しは Track C のトークン駆動と異なる。移せるのは課題設計と更新間隔を変える発想であり、実時間や材料定数はこの比較の入力にしない。[Furuta ら個別レビュー](survey.md#macromagnetic-simulation-for-reservoir-computing-utilizing-spin-dynamics-in-magnetic-tunnel-junctions) · [Taniguchi ら個別レビュー](survey.md#spintronic-reservoir-computing-without-driving-current-or-magnetic-field)。根拠は Furuta らの PDF pp. 4–6、p. 8、図4、Taniguchi らの PDF p. 5、図3、p. 9。 |

**統合した判断**　既存研究は、凍結言語モデルに履歴を加える比較と、磁化の履歴を遅延別に測る比較の両方を支持する。今回の Orbit–LLG では、完了済み7タスクで持ち越し版はベースの誤答を2問改善し、正答を2問悪化させた。次に必要なのは、同じ入出力構造・学習予算のもとで、持ち越す状態の種類だけを変える比較。[Orbit 比較の途中結果](../analysis/simulations/orbit-public-interim-20261121-0858/report.md)

## 次の設計判断

**引用から選んだ次の文献**　再帰対照と遅延課題の文献を優先し、GSM8K と NARMA の文献は対応する評価を行う際に読む。[取得・レビュー候補](to-acquire.md)

**提案**　標準 Transformer、汎用再帰対照、LLG の学習予算と評価データを揃え、検索正答率を遅延別に比較する。同じコーパス分割で次トークン損失も測る。汎用再帰対照に対する利得が複数シードで再現した場合に、状態の持ち越し、歳差、減衰を個別に調べる。上記の文献からは、Track C のトークン間隔を YIG の実時間に換算する条件はまだ定まらない。

## Selective recurrence and GSM8K evaluation controls

### Research question

How can Track C separate the effect of LLG dynamics from the effects of generic recurrent state and the GSM8K evaluation protocol?

### Papers and evidence

- Gu and Dao show an input-dependent discrete recurrence, describe how past state can be suppressed, and compare selective and time-invariant updates on selective copying (PDF p. 6, Algorithms 1–2, p. 9, §3.5, and p. 11, Table 1). This provides a recurrent control and a selectivity ablation. [Survey entry](survey.md#mamba-linear-time-sequence-modeling-with-selective-state-spaces)
- Kojima et al. separate reasoning generation from final-answer extraction and show that the GSM8K score depends on the prompting protocol for the same model (PDF pp. 4–5, Fig. 2 and §4, and p. 6, Table 1). This provides an evaluation control. [Survey entry](survey.md#large-language-models-are-zero-shot-reasoners)

### Comparison and synthesis

Mamba changes the model state transition and measures selective copying. Kojima et al. change the inference protocol and measure arithmetic accuracy. For the Orbit comparison, these results motivate two independently controlled factors: the recurrent update and the evaluation protocol. Whether LLG improves retrieval or GSM8K over a matched selective recurrence remains open.

### Open questions and next decision

Compare a stateless control, an input-independent recurrence, a selective recurrence and the LLG adapter under matched projections and training budget. Reset state at sample boundaries, then measure retrieval by delay. If GSM8K is rerun, fix the prompt, decoder and parser within each comparison and report separately for each prompt protocol.

## Prior art for a trained exchange-LLG language adapter

### Research question

Which elements of the Track C exchange-ring adapter are established in earlier work, and which require a direct comparison before a publication claim?

### Papers and evidence

- Bhattacharjee and Lee use a spin Hamiltonian to interpret existing GPT-2 heads and propose stochastic LLG for sampling (PDF pp. 3–6 and 6–9, Eq. 9). [Survey entry](survey.md#testing-the-spin-bath-view-of-self-attention-a-hamiltonian-analysis-of-gpt-2-transformer)
- Huo and Johnson develop the spin-bath interpretation of attention (PDF pp. 2–4, Eqs. 1–2). [Survey entry](survey.md#capturing-ais-attention-physics-of-repetition-hallucination-bias-and-beyond)
- Zavatone-Veth and Pehlevan study temporal correlations in extended-context kinetic spin models (PDF pp. 4–7, Figs. 1–4, and p. 11, §VI). [Survey entry](survey.md#a-note-on-the-dynamics-of-extended-context-disordered-kinetic-spin-models)
- Aizpurua et al. report held-out perplexity and a less constrained control for a trained quantum-circuit adapter on a frozen model (PDF p. 6). [Survey entry](survey.md#quantum-enhanced-large-language-models-on-quantum-hardware-via-cayley-unitary-adapters)
- Castro et al. demonstrate numerically that ring geometry can support different collective phase patterns in dipolar-coupled driven oscillators (PDF pp. 2–3, Fig. 1). [Survey entry](survey.md#mutual-synchronization-of-spin-torque-oscillators-within-a-ring-array)

### Comparison and synthesis

The GPT-2 study establishes a close LLG language-generation proposal alongside measured attention-head interventions. The kinetic models study autoregressive spin correlations, the Cayley study evaluates trained internal adapters, and the oscillator study establishes ring phase dynamics under a different coupling. The project hypothesis is that signed exchange changes the usefulness of carried state inside a frozen language model. The reviewed passages do not establish this effect.

### Open questions and next decision

Measure the interaction of signed exchange and state carry on controlled delayed retrieval with a matched selective recurrence and a stateless control, reporting multiple seeds and paired uncertainty. Check the published GPT-2 article against the preprint and review Dale et al.'s exchange/topology controls when the full chapter is accessible.
